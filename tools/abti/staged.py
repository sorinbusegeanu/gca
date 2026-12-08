"""Persistent, independently resumable ABTI investigation stages."""
from __future__ import annotations

import hashlib
import json
import multiprocessing
import os
import re
import signal
import queue as queue_module
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from tools.codex_session import CodexSession

ROOT = Path(__file__).resolve().parents[2]
MAX_PARALLEL_INVESTIGATIONS = 4
MAX_ISSUE_WINDOWS = 6
MAX_ISSUE_WINDOW_EVENTS = 12
MAX_PRIOR_ASSESSMENTS = 12
MAX_INVESTIGATION_PROMPT_BYTES = 800_000
MIN_INVESTIGATION_TIMEOUT_S = 90
DEFAULT_ISSUE_TIMEOUT_S = 200
DEFAULT_TOTAL_INVESTIGATION_BUDGET_S = 1500
CONSOLIDATION_RESERVE_S = 30
CATEGORIES = {'DEFECT', 'CAPABILITY_GAP', 'ROADMAP', 'OPTIMIZATION', 'INVESTIGATION'}
SEVERITIES = {'critical', 'high', 'medium', 'low'}
CLASSIFICATION_GUIDANCE = (
    "Classify by observed cause. An implemented capability behaves incorrectly when it violates its contract. "
    "For a confirmed enabled-capability defect, recommend a correction to the current implementation version. "
    "For an enabled and implemented capability, use DEFECT when behavior violates its contract or loses "
    "supported evidence; use OPTIMIZATION for optimization opportunities when it operates correctly but its effectiveness can be improved. "
    "Use ROADMAP only when the necessary capability is not implemented and explicitly planned for a future "
    "milestone; use ROADMAP only for genuinely unimplemented capability. CAPABILITY_GAP is not the disposition for a failed enabled implementation when a current "
    "correction or optimization applies. INVESTIGATION means evidence does not establish the cause. Never "
    "classify a functional defect in an implemented component as ROADMAP merely because related functionality "
    "is planned later; do not classify a functional defect as a future-roadmap item. For an enabled and implemented failure, choose current-version DEFECT for a contract "
    "violation or OPTIMIZATION for correct but ineffective behavior. "
    "Rank issues by expected normalized-score improvement first, then evidence strength, frequency, "
    "progression impact, severity and regression risk. Completed investigations must cite exact trace "
    "event or observation IDs and repository-relative source files plus function or line references."
)
ISSUE_FIELDS = ('issue_id', 'title', 'category', 'severity', 'functions', 'affected_games',
    'evidence', 'source', 'root_cause', 'roadmap_milestone', 'target_version',
    'blocks_progression', 'needs_investigation', 'investigation_priority', 'investigation_question',
    'candidate_roadmap_associations')


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent,
                                         prefix='.abti-', delete=False) as stream:
            name = stream.name
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if name and os.path.exists(name):
            os.unlink(name)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


def allocate_issue_timeouts(issues, complexity_by_id, *, available_s, max_call_s,
                            minimum_s=MIN_INVESTIGATION_TIMEOUT_S,
                            max_workers=MAX_PARALLEL_INVESTIGATIONS):
    """Give each selected issue its full timeout or defer the batch."""
    if not issues or available_s <= 0 or max_call_s <= 0:
        return {}
    workers = max(1, int(max_workers))
    waves = (len(issues) + workers - 1) // workers
    if available_s + 1e-9 < waves * float(max_call_s):
        return {}
    return {issue['issue_id']: float(max_call_s) for issue in issues}


def rank_issues(issues, *, previous_items, rerun=()):
    """Rank independent investigations by score potential before urgency."""
    impact = {'high_potential': 0, 'medium_potential': 1,
              'low_potential': 2, 'unknown': 3}
    severity = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
    urgency = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
    rerun = set(rerun)
    return sorted((issue for issue in issues if issue.get('needs_investigation')),
        key=lambda issue: (
            issue.get('issue_id') not in rerun,
            impact.get(issue.get('expected_normalized_score_impact'), 3),
            not bool(issue.get('blocks_progression')),
            severity.get(issue.get('severity'), 4),
            previous_items.get(issue.get('issue_id'), {}).get('status') != 'incomplete',
            urgency.get(str(issue.get('investigation_priority', '')).lower(), 4),
            issue.get('issue_id', '')))


def run_parallel_jobs(jobs, *, max_workers=MAX_PARALLEL_INVESTIGATIONS):
    """Yield keyed results as a bounded pool completes independent jobs."""
    jobs = list(jobs)
    if not jobs:
        return
    with ThreadPoolExecutor(max_workers=min(max_workers, len(jobs))) as pool:
        futures = {}
        for job in jobs:
            if len(job) == 2:
                key, function = job
                args, kwargs = (), {}
            else:
                key, function, args, kwargs = job
            futures[pool.submit(function, *args, **kwargs)] = key
        for future in as_completed(futures):
            yield futures[future], future.result()


def file_digest(path):
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def load(path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def _string():
    return {'type': 'string'}


ISSUE_SCHEMA = {'type': 'object', 'additionalProperties': False, 'properties': {
    **{name: _string() for name in ISSUE_FIELDS if name not in {'functions', 'blocks_progression',
        'needs_investigation', 'candidate_roadmap_associations'}},
    'category': {'type': 'string', 'enum': sorted(CATEGORIES)},
    'severity': {'type': 'string', 'enum': sorted(SEVERITIES)},
    'functions': {'type': 'array', 'items': {'type': 'string', 'enum': [f'F{i}' for i in range(1, 10)]}},
    'candidate_roadmap_associations': {'type': 'array', 'items': _string()},
    'expected_normalized_score_impact': {'type': 'string', 'enum': [
        'high_potential', 'medium_potential', 'low_potential', 'unknown']},
    'blocks_progression': {'type': 'boolean'}, 'needs_investigation': {'type': 'boolean'},
}, 'required': [*ISSUE_FIELDS, 'expected_normalized_score_impact']}
DECISION_ASSESSMENT_SCHEMA = {'type': 'object', 'additionalProperties': False,
    'properties': {'game_id': _string(), 'event_id': _string(), 'observation_id': _string(),
        'component': {'type': 'string', 'enum': ['cpu', 'tactical_llm', 'strategic_llm']},
        'classification': {'type': 'string', 'enum': ['effective', 'ineffective', 'erroneous', 'inconclusive']},
        'confidence': {'type': 'number', 'minimum': 0, 'maximum': 1},
        'causal_status': {'type': 'string', 'enum': ['demonstrated', 'associated', 'unresolved']},
        'reason': _string(), 'evidence_references': {'type': 'array', 'items': _string()},
        'screenshot_paths': {'type': 'array', 'items': _string()},
        'visual_appropriateness': {'type': 'string', 'enum': ['appropriate', 'inappropriate', 'unclear']},
        'visual_evidence_basis': _string()},
    'required': ['game_id', 'event_id', 'observation_id', 'component', 'classification',
        'confidence', 'causal_status', 'reason', 'evidence_references', 'screenshot_paths',
        'visual_appropriateness', 'visual_evidence_basis']}
CLASSIFICATION_SCHEMA = {'type': 'object', 'additionalProperties': False,
    'properties': {'issues': {'type': 'array', 'items': ISSUE_SCHEMA},
        'decision_assessments': {'type': 'array', 'items': DECISION_ASSESSMENT_SCHEMA,
            'maxItems': 24}}, 'required': ['issues', 'decision_assessments']}
INVESTIGATION_FIELDS = ('status', 'confirmed_evidence', 'root_cause', 'confidence', 'source',
                        'correction', 'test', 'acceptance', 'updated_classification', 'uncertainties',
                        'decision_assessments')
CLASSIFICATION_UPDATE_SCHEMA = {'type': 'object', 'additionalProperties': False,
    'properties': {'category': {'type': 'string', 'enum': sorted(CATEGORIES)},
        'severity': {'type': 'string', 'enum': sorted(SEVERITIES)},
        'functions': {'type': 'array', 'items': {'type': 'string', 'enum': [f'F{i}' for i in range(1, 10)]}},
        'roadmap_milestone': _string(), 'target_version': _string(),
        'blocks_progression': {'type': 'boolean'}, 'justification': _string()},
    'required': ['category', 'severity', 'functions', 'roadmap_milestone', 'target_version',
                 'blocks_progression', 'justification']}
INVESTIGATION_SCHEMA = {'type': 'object', 'additionalProperties': False,
    'properties': {**{name: _string() for name in INVESTIGATION_FIELDS
                      if name != 'decision_assessments'},
                   'decision_assessments': {'type': 'array', 'items': DECISION_ASSESSMENT_SCHEMA,
                       'maxItems': 24},
                   'status': {'type': 'string', 'enum': ['complete', 'incomplete']},
                   'updated_classification': CLASSIFICATION_UPDATE_SCHEMA},
    'required': list(INVESTIGATION_FIELDS)}


def validate(value, schema, path='$'):
    kind = schema['type']
    valid = (isinstance(value, dict) if kind == 'object' else
             isinstance(value, list) if kind == 'array' else
             isinstance(value, str) if kind == 'string' else
             type(value) is bool if kind == 'boolean' else
             isinstance(value, (int, float)) and not isinstance(value, bool)
                if kind == 'number' else False)
    if not valid:
        raise ValueError(f'{path}: expected {kind}')
    if 'enum' in schema and value not in schema['enum']:
        raise ValueError(f'{path}: invalid value {value!r}')
    if kind == 'object':
        missing = set(schema.get('required', ())) - value.keys()
        extra = value.keys() - schema['properties'].keys()
        if missing or extra:
            raise ValueError(f'{path}: missing {sorted(missing)}, unexpected {sorted(extra)}')
        for key, item in value.items():
            validate(item, schema['properties'][key], f'{path}.{key}')
    elif kind == 'array':
        if 'maxItems' in schema and len(value) > schema['maxItems']:
            raise ValueError(f'{path}: exceeds maxItems {schema["maxItems"]}')
        for index, item in enumerate(value):
            validate(item, schema['items'], f'{path}[{index}]')
    elif kind == 'number':
        if 'minimum' in schema and value < schema['minimum']:
            raise ValueError(f'{path}: below minimum {schema["minimum"]}')
        if 'maximum' in schema and value > schema['maximum']:
            raise ValueError(f'{path}: above maximum {schema["maximum"]}')


def _child(queue, prompt, schema, model, reasoning, directory, timeout):
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        os.setsid()
        session = CodexSession(root=ROOT, run_dir=directory, model=model, reasoning_effort=reasoning,
                               turn_timeout_s=timeout, record_events=True, wait_for_usage_limit=False)
        preflight = session.readonly_sandbox_preflight()
        if preflight.get('status') != 'available':
            raise RuntimeError(f"read-only sandbox unavailable: {preflight.get('error', preflight)}")
        queue.put(('ok', session.turn(prompt, schema, sandbox='read-only')))
    except BaseException as exc:
        queue.put(('error', f'{type(exc).__name__}: {exc}'))


def codex_call(prompt, schema, model, reasoning, directory, timeout):
    # A worker process gives each call a wall-clock limit even if Codex streams output.
    ctx = multiprocessing.get_context('fork')
    queue = ctx.Queue()
    worker = ctx.Process(target=_child, args=(queue, prompt, schema, model, reasoning, directory, timeout))
    worker.start()
    try:
        state, result = queue.get(timeout=timeout)
    except queue_module.Empty:
        try:
            os.killpg(worker.pid, signal.SIGTERM)
        except (ProcessLookupError, PermissionError):
            worker.terminate()
        worker.join(5)
        if worker.is_alive():
            try:
                os.killpg(worker.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                worker.kill()
            worker.join(5)
        raise TimeoutError(f'investigation exceeded {timeout:.1f}s wall-clock budget')
    finally:
        worker.join(5)
        queue.close()
    if state != 'ok':
        raise RuntimeError(result)
    validate(result, schema)
    return result


def roadmap_versions(text=None):
    """Read the version labels in the authoritative roadmap summary table."""
    path = ROOT / 'docs/roadmap.md'
    text = text if text is not None else (path.read_text(encoding='utf-8') if path.is_file() else '')
    summary = text.split('## Historical milestones:', 1)[0]
    versions = set()
    for line in summary.splitlines():
        match = re.match(r'^\|\s*(V\d+(?:\.\d+)*)(?:\s|/|\|)', line)
        if match:
            versions.add(match.group(1))
    return versions


def _version_in(value, versions):
    if value == 'Unresolved':
        return True
    found = re.findall(r'(?<![A-Za-z0-9])V\d+(?:\.\d+)*(?![A-Za-z0-9])', value or '')
    return bool(found) and all(version in versions for version in found)


def validate_classification(value, versions, current_version=None):
    value.setdefault('decision_assessments', [])
    # Older persisted classifications predate the score-impact field. Keep
    # them reusable, while the structured response schema requires it on new
    # model-generated classifications.
    for issue in value.get('issues', []):
        issue.setdefault('expected_normalized_score_impact', 'unknown')
    validate(value, CLASSIFICATION_SCHEMA)
    register = (ROOT/'docs/abti-issues.md').read_text(encoding='utf-8')
    for issue in value['issues']:
        allowed_targets = set(versions)
        if issue['category'] == 'DEFECT' and current_version:
            allowed_targets.add(current_version)
        if issue['target_version'] != 'Unresolved' and issue['target_version'] not in allowed_targets:
            raise ValueError(f"{issue['issue_id']}: target_version {issue['target_version']!r} is absent from the authoritative roadmap and current benchmark version")
        if not _version_in(issue['roadmap_milestone'], versions):
            raise ValueError(f"{issue['issue_id']}: roadmap_milestone {issue['roadmap_milestone']!r} is unresolved or invalid")
        for candidate in issue['candidate_roadmap_associations']:
            if candidate != 'Unresolved' and not _version_in(candidate, versions):
                raise ValueError(f"{issue['issue_id']}: candidate roadmap association {candidate!r} is invalid")
        row = re.search(rf'^\|\s*{re.escape(issue["issue_id"])}\s*·[^\n]*$', register, re.MULTILINE)
        if row:
            registered = re.search(r'\|\s*(V\d+(?:\.\d+)*)\s*/\s*(V\d+(?:\.\d+)*|Unresolved)\s*\|', row.group(0))
            if registered and registered.group(1) not in versions:
                raise ValueError(f"{issue['issue_id']}: registered milestone {registered.group(1)!r} is absent from the authoritative roadmap")
            if registered and registered.group(2) not in versions | {'Unresolved'}:
                raise ValueError(f"{issue['issue_id']}: registered target {registered.group(2)!r} is absent from the authoritative roadmap")


def validate_and_consolidate_classification(value, versions, current_version=None):
    validate_classification(value, versions, current_version)
    unique = {}
    for issue in value['issues']:
        ident = issue['issue_id']
        for field in ('title', 'evidence', 'roadmap_milestone', 'target_version'):
            if not issue[field].strip():
                raise ValueError(f'{ident}: {field} is empty')
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', ident):
            raise ValueError(f'invalid issue ID {ident!r}')
        if ident in unique:
            prior = unique[ident]
            if issue['category'] != prior['category']:
                raise ValueError(f'conflicting categories for {ident}')
            for field in ('evidence', 'affected_games'):
                if issue[field] not in prior[field]:
                    prior[field] += '; ' + issue[field]
            prior['functions'] = sorted(set(prior['functions']) | set(issue['functions']))
            prior['blocks_progression'] |= issue['blocks_progression']
            prior['needs_investigation'] |= issue['needs_investigation']
        else:
            unique[ident] = issue
    value['issues'] = list(unique.values())
    return value


def validate_investigation(value, versions, current_version=None):
    validate(value, INVESTIGATION_SCHEMA)
    update = value['updated_classification']
    allowed_targets = set(versions)
    if update['category'] == 'DEFECT' and current_version:
        allowed_targets.add(current_version)
    if update['target_version'] != 'Unresolved' and update['target_version'] not in allowed_targets:
        raise ValueError(f"updated_classification.target_version {update['target_version']!r} is absent from the authoritative roadmap and current benchmark version")
    if not _version_in(update['roadmap_milestone'], versions):
        raise ValueError(f"updated_classification.roadmap_milestone {update['roadmap_milestone']!r} is unresolved or invalid")
    if value['status'] == 'complete':
        evidence = value['confirmed_evidence']
        if not re.search(r'\b(?:event(?:_id)?|observation(?:_id)?)\s*[:=]\s*[A-Za-z0-9_:-]+', evidence, re.I):
            raise ValueError('completed investigation lacks an exact trace event or observation reference')
        source = value['source']
        if not re.search(r'\b(?:harnesses|gca|env|tools)/[A-Za-z0-9_./-]+\.py(?::\d+|::[A-Za-z_][A-Za-z0-9_.]*)', source):
            raise ValueError('completed investigation lacks a repository source reference with a function or line')
        if value['root_cause'].strip().lower() in {'unknown', 'unavailable', 'not established', 'cause', 'tbd'}:
            raise ValueError('completed investigation lacks a confirmed root cause')
        if len(value['correction'].split()) < 5:
            raise ValueError('completed investigation lacks a concrete corrective action')


def _merge_text(old, new, old_label='Previously established', new_label='Latest investigation'):
    old, new = str(old or '').strip(), str(new or '').strip()
    if not old:
        return new
    if not new or old == new:
        return old
    return f'{old_label}: {old}\n\n{new_label}: {new}'


def _merge_investigation(old, new):
    if not old:
        return new
    merged = dict(new)
    for key in ('confirmed_evidence', 'root_cause', 'confidence', 'source', 'correction',
                'test', 'acceptance', 'uncertainties'):
        merged[key] = _merge_text(old.get(key), new.get(key))
    assessments = list(old.get('decision_assessments') or [])
    keys = {(item.get('event_id'), item.get('component'), item.get('classification'), item.get('reason'))
            for item in assessments}
    for item in new.get('decision_assessments') or []:
        key = (item.get('event_id'), item.get('component'), item.get('classification'), item.get('reason'))
        if key not in keys:
            assessments.append(item)
            keys.add(key)
    merged['decision_assessments'] = assessments[-48:]
    # Classification changes are proposals and remain a single validated object;
    # the previous proposal is preserved in the separate provenance history.
    return merged


def _registered_issue_excerpt(register, issue_id):
    heading = re.search(rf'^##\s+{re.escape(issue_id)}\b', register, flags=re.MULTILINE)
    if not heading:
        return ''
    end = re.search(r'^##\s+', register[heading.end():], flags=re.MULTILINE)
    stop = heading.end() + end.start() if end else len(register)
    return register[heading.start():stop].strip()


def _compact_prior_investigation(value):
    """Bound cached narrative and assessment data before embedding it in a prompt."""
    if not isinstance(value, dict):
        return None
    result = {key: str(value.get(key) or "")[:8000] for key in (
        "status", "confirmed_evidence", "root_cause", "confidence", "source",
        "correction", "test", "acceptance", "uncertainties")}
    assessments = []
    for row in (value.get("decision_assessments") or [])[-MAX_PRIOR_ASSESSMENTS:]:
        if not isinstance(row, dict):
            continue
        assessments.append({key: (str(row.get(key))[:1000] if row.get(key) is not None else None)
            for key in ("game_id", "event_id", "observation_id", "component", "classification",
                        "confidence", "causal_status", "visual_appropriateness",
                        "visual_evidence_basis", "reason", "evidence_references", "screenshot_paths")})
    result["decision_assessments"] = assessments
    classification = value.get("updated_classification")
    if isinstance(classification, dict):
        result["updated_classification"] = {
            key: (str(classification.get(key) or "")[:4000]
                if key in {"justification", "category", "severity", "functions",
                           "roadmap_milestone", "target_version"}
                else classification.get(key))
            for key in ("category", "severity", "functions", "roadmap_milestone",
                        "target_version", "blocks_progression", "justification")
            if key in classification
        }
    else:
        result["updated_classification"] = None
    return result


def _compact_trace_event(row):
    """Keep correlation and decision evidence without embedding raw prompts/images."""
    kind, payload = row.get('event_type'), row.get('payload') or {}
    common = {'event_id', 'event_type', 'sequence', 'episode_id', 'game_id',
              'elapsed_gameplay_s', 'timestamp_monotonic', 'correlations'}
    fields = {
        'agent.decision': {'step', 'elapsed_s', 'observation_id', 'action', 'controller_id',
            'lifecycle', 'hybrid', 'executed_actions', 'previous_action_result'},
        'input.dispatched': {'execution_id', 'parent_execution_id', 'controller_id', 'candidate_id',
            'source_observation_id', 'action', 'event', 'key', 'button', 'client_x', 'client_y',
            'input_dispatch_monotonic_s', 'coordinate_space'},
        'model.request': {'request_id', 'observation_id', 'request_started_monotonic_s',
            'response_deadline_monotonic_s', 'lifecycle_state'},
        'model.response': {'request_id', 'observation_id', 'state', 'latency_s', 'error',
            'validation', 'response_arrived_monotonic_s'},
    }.get(kind)
    if fields is None:
        fields = {'request_id', 'proposal_id', 'observation_id', 'state', 'kind', 'reason',
                  'signature_id', 'label', 'confidence', 'execution_id', 'controller_id',
                  'candidate_id', 'source_observation_id', 'action', 'event', 'key', 'button',
                  'input_dispatch_monotonic_s', 'monotonic_s', 'visual_findings', 'evidence',
                  'status', 'error'}
    compact = {key: row.get(key) for key in common if row.get(key) is not None}
    selected = {key: payload[key] for key in fields if key in payload}
    # Decision payloads are the one useful nested trace record. Remove images,
    # prompt text, large action/effect arrays and cap each event deterministically.
    if kind == 'agent.decision' and isinstance(selected.get('hybrid'), dict):
        hybrid = selected['hybrid']
        selected['hybrid'] = {key: hybrid[key] for key in (
            'selected_execution_mode', 'execution_lifecycle_owner', 'cpu_suppressed_by_lifecycle',
            'lifecycle', 'action_rejections', 'recognized_visual_signatures',
            'learned_penalty_effect', 'proposal_id', 'macro_id', 'response_mode') if key in hybrid}
    compact['payload'] = selected
    encoded = json.dumps(compact, ensure_ascii=False, default=str)
    if len(encoded) > 3000:
        compact['payload'] = {'truncated': encoded[:2500]}
    return compact


def _compact_metric(value):
    if isinstance(value, list):
        return {'count': len(value), 'samples': [_compact_metric(item) for item in value[:5]]}
    if isinstance(value, dict):
        return {key: _compact_metric(item) for key, item in list(value.items())[:24]}
    if isinstance(value, str):
        return value[:500]
    return value


def _issue_evidence_context(data, root, issue):
    games = [part.strip() for part in re.split(r'[,;]', issue.get('affected_games', '')) if part.strip()]
    if any(item.lower() in {'all', 'all four games'} for item in games):
        games = list((data.get('per_game') or {}).keys())
    normalize = lambda value: re.sub(r'[^a-z0-9]+', '', value.lower())
    wanted = {normalize(game) for game in games}
    game_rows = {game: row for game, row in (data.get('per_game') or {}).items()
                 if not wanted or normalize(game) in wanted or
                 any(token in normalize(game) or normalize(game) in token for token in wanted)}
    checks = []
    terms = set(re.findall(r'[a-z0-9_-]{4,}', (issue.get('title', '') + ' ' + issue.get('investigation_question', '')).lower()))
    for check in data.get('checks', []):
        text = json.dumps(check, ensure_ascii=False).lower()
        if check.get('status') in {'FAIL', 'WARNING', 'INSUFFICIENT_EVIDENCE'} and (
                not wanted or any(game in text for game in wanted) or
                any(term in text for term in terms)):
            checks.append(check)
    evidence_text = issue.get('evidence', '') + ' ' + issue.get('source', '')
    ids = set(re.findall(r'\b[0-9a-f]{32}\b', evidence_text, flags=re.I))
    observation_numbers = {int(value) for value in re.findall(r'(?:observation[_:-])0*(\d+)', evidence_text, flags=re.I)}
    traces, screenshots = [], []
    episode_root = Path(root) / 'episodes'
    if episode_root.is_dir():
        for episode in sorted(p for p in episode_root.iterdir() if p.is_dir()):
            if wanted and not any(game in normalize(episode.name) or
                                  normalize(episode.name) in game for game in wanted):
                continue
            path = episode/'trace.jsonl'
            try:
                # Use the same gzip, multipart and manifest-integrity reader as
                # deterministic analysis. Import lazily to avoid the module
                # initialization cycle (analysis owns this staged workflow).
                from .analysis import _read_jsonl
                rows, read_errors = _read_jsonl(path)
                if read_errors:
                    traces.append({'episode': episode.name, 'artifact_errors': read_errors[:8]})
            except (OSError, ValueError, json.JSONDecodeError):
                continue
            matched = []
            for index, row in enumerate(rows):
                payload = row.get('payload') or {}
                text = json.dumps(row, ensure_ascii=False).lower()
                if row.get('event_id') in ids:
                    matched.append(index)
                elif observation_numbers and any(int(n) in observation_numbers for n in
                        re.findall(r'(?:observation[_:-])0*(\d+)', text, flags=re.I)):
                    matched.append(index)
                elif not (ids or observation_numbers) and (row.get('event_type') in {
                        'visual.rejection_detected', 'visual.rejection_unattributed', 'visual.penalty_applied',
                        'lifecycle.transition', 'agent.decision', 'input.dispatched', 'model.response'}
                        and any(term in text for term in terms)):
                    matched.append(index)
            indices = sorted({i + offset for index in matched for offset in range(-3, 4)
                              for i in [index] if 0 <= i + offset < len(rows)})
            for index in indices[:40]:
                traces.append({'episode': episode.name, 'line': index + 1,
                               'event': _compact_trace_event(rows[index])})
                event = rows[index]
                evidence_payload = event.get('payload') or {}
                image_ref = (evidence_payload.get('path') if
                    event.get('event_type') == 'evidence.screenshot_retained' else
                    evidence_payload.get('screenshot'))
                if isinstance(image_ref, str):
                    candidate = episode / image_ref
                    if candidate.is_file() and candidate.suffix.lower() in {'.png', '.jpg', '.jpeg'}:
                        screenshots.append(str(candidate.relative_to(Path(root))))
            for number in observation_numbers:
                for directory in ('screenshots', 'observations', 'evidence'):
                    for suffix in ('.png', '.jpg', '.jpeg'):
                        candidate = episode / directory / f'observation_{number:06d}{suffix}'
                        if candidate.is_file():
                            screenshots.append(str(candidate.relative_to(Path(root))))
            # Existing issue evidence may name screenshots directly.
            for number in observation_numbers:
                candidate = episode/'observations'/f'observation_{number:06d}.png'
                if candidate.is_file():
                    screenshots.append(str(candidate.relative_to(Path(root))))
    source_context = []
    for name in sorted(set(re.findall(r'(?:harnesses|gca|env|tools)/[A-Za-z0-9_./-]+\.py', issue.get('source', '')))):
        path = ROOT/name
        try:
            content = path.read_text(encoding='utf-8')
        except OSError:
            continue
        funcs = re.findall(r'\b([A-Za-z_]\w*)\s*\(', issue.get('source', ''))
        lines = content.splitlines()
        selected = set()
        for line_no, line in enumerate(lines):
            if any(re.search(rf'\b(?:def|class)\s+{re.escape(func)}\b', line) for func in funcs):
                selected.update(range(max(0, line_no-2), min(len(lines), line_no+80)))
        if not selected:
            selected.update(range(min(100, len(lines))))
        source_context.append({'path': name, 'excerpt': '\n'.join(f'{i+1}: {lines[i]}' for i in sorted(selected)[:100])})
    windows = [window for window in data.get('component_trace_windows', [])
        if not wanted or normalize(window.get('game_id', '')) in wanted or
        any(normalize(game) in normalize(window.get('game_id', '')) for game in games)]
    windows.sort(key=lambda row: (not bool(row.get('screenshot_ref')),
        row.get('classification') not in {'erroneous', 'ineffective'},
        row.get('game_id', ''), row.get('observation_id', '')))
    return {'per_game_metrics': game_rows, 'relevant_checks': checks[:20],
            'trace_events': traces[:60], 'screenshots': sorted(set(screenshots))[:20],
            'component_decision_windows': [{**window,
                'events': (window.get('events') or [])[:MAX_ISSUE_WINDOW_EVENTS]}
                for window in windows[:MAX_ISSUE_WINDOWS]],
            'source_excerpt': source_context}


def _classification_decision_windows(data, limit=12):
    """Compact sampled weak decisions with retained screenshots for Stage 2 review."""
    windows = []
    relevant = {'agent.decision', 'input.dispatched', 'action.execution_feedback',
        'action.effect_observed', 'learning.action_trial', 'reward.objective_event',
        'learning.objective_reward', 'evaluator.score', 'observation.available'}
    payload_keys = {'request_id', 'candidate_id', 'trial_id', 'execution_id', 'owner',
        'component', 'action', 'selected_action', 'actual_action', 'intended_effect',
        'expected_effect', 'observed_effect', 'state', 'reason', 'status', 'valid',
        'accepted', 'rejection_reason', 'score', 'current_score', 'best_score',
        'observation_id', 'source_observation_id', 'target', 'goal', 'recommendation',
        'decision', 'response_mode', 'execution_mode', 'latency_s', 'duration_s'}
    for row in data.get('component_trace_windows', []):
        events = [event for event in row.get('events', []) if event.get('event_type') in relevant]
        compact_events = []
        for event in events[:6]:
            payload = event.get('payload') if isinstance(event.get('payload'), dict) else {}
            compact_events.append({key: event.get(key) for key in (
                'event_id', 'event_type', 'sequence', 'game_id', 'episode_id',
                'elapsed_gameplay_s', 'timestamp_monotonic', 'correlations')
                if event.get(key) is not None} | {
                    'payload': {key: str(value)[:220] if isinstance(value, str) else value
                                for key, value in payload.items() if key in payload_keys}})
        windows.append({key: row.get(key) for key in (
            'game_id', 'episode_id', 'classification', 'reason', 'observation_id', 'component',
            'screenshot_ref', 'screenshot_context', 'action_screenshot_pair')}
            | {'events': compact_events})
    windows.sort(key=lambda row: (not bool(row.get('screenshot_ref')),
        row.get('classification') not in {'erroneous', 'ineffective'},
        row.get('game_id', ''), row.get('observation_id', '')))
    return windows[:limit]


def _compact_functional_classification(data):
    """Keep G1-G6 classification evidence useful without copying verbose timelines."""
    groups = {
        'G1': ('event_count', 'initial_objective', 'objective_status', 'initialization_event_id',
               'initialization_latency_s', 'refinement_count'),
        'G2': ('event_count', 'lifecycle_state_counts', 'lifecycle_state_seconds',
               'uncertain_lifecycle_time_fraction', 'lifecycle_gate_status', 'player_identity',
               'relevant_entities', 'entity_update_counts_by_role', 'spatial_snapshot_count',
               'spatial_update_interval_s_mean', 'spatial_source_freshness_s_max'),
        'G3': ('event_count', 'decision_count'),
        'G4': ('event_count', 'confirmed_physical_actions', 'action_counts',
               'execution_feedback_states', 'execution_failure_count', 'execution_duration_s_mean',
               'max_inter_dispatch_gap_s'),
        'G5': ('event_count', 'objective_reward_pipeline', 'indicator_measurement_count',
               'valid_measurements', 'attributed_objective_rewards'),
        'G6': ('event_count', 'learning_event_counts', 'learning_updates',
               'objective_learning_enabled', 'objective_learning_updates'),
    }
    sample_fields = ('event_id', 'observation_id', 'candidate_id', 'trial_id', 'execution_id',
                     'status', 'state', 'reason', 'expected_effect', 'observed_effect',
                     'behavior_id', 'action', 'target', 'source')
    result = {}
    for game, row in (data.get('per_game') or {}).items():
        compact_groups = {}
        for group_id, values in (row.get('groups') or {}).items():
            if group_id not in groups:
                continue
            summary = {key: _compact_metric(values.get(key)) for key in groups[group_id] if key in values}
            for key, value in values.items():
                if isinstance(value, list) and value:
                    summary[key + '_count'] = len(value)
                    if key in {'behavior_transitions', 'selected_behaviours', 'execution_problems',
                               'progress_events', 'learned_mechanics', 'behavioural_adaptations'}:
                        summary[key + '_samples'] = [{field: str(item[field])[:180]
                            for field in sample_fields if field in item}
                            for item in value[:3] if isinstance(item, dict)]
            compact_groups[group_id] = summary
        result[game] = {'groups': compact_groups,
                        'findings': row.get('findings', [])[:12]}
    return result


def _investigate_issue_worker(*, issue, prompt, prior_result, previous_item,
                              versions, current_version, model, reasoning, output, timeout_s):
    """Run one independent read-only investigation and persist its result."""
    begin = time.monotonic()
    item = dict(previous_item)
    try:
        response = codex_call(prompt, INVESTIGATION_SCHEMA, model, reasoning,
                              output/'calls'/issue['issue_id'], timeout_s)
        try:
            validate_investigation(response, versions, current_version)
        except ValueError as exc:
            if response.get('status') != 'complete' or not str(exc).startswith('completed investigation'):
                raise
            response['status'] = 'incomplete'
            response['uncertainties'] = _merge_text(response.get('uncertainties'),
                f'Completion validation: {exc}', new_label='Validation gap')
            validate_investigation(response, versions, current_version)
        if response['status'] == 'complete':
            for field in ('confirmed_evidence', 'root_cause', 'confidence', 'source',
                          'correction', 'test', 'acceptance'):
                if not response[field].strip():
                    raise ValueError(f"{issue['issue_id']}: completed investigation has empty {field}")
        response = _merge_investigation(prior_result, response)
        file = output/'issues'/f"{issue['issue_id']}.json"
        if prior_result and prior_result != response:
            history_file = output/'issues'/f"{issue['issue_id']}.history.json"
            history = load(history_file) or []
            entry = {'fingerprint': previous_item.get('fingerprint'),
                     'recorded_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                     'result': prior_result}
            if entry not in history:
                history.append(entry)
            atomic_json(history_file, history)
        atomic_json(file, response)
        item.update(status=response['status'], last_attempt_status=response['status'])
        return response, item, time.monotonic()-begin
    except Exception as exc:
        item.update(status='timed_out' if isinstance(exc, TimeoutError) else 'failed',
                    error=f'{type(exc).__name__}: {exc}')
        item['last_attempt_status'] = item['status']
        if prior_result:
            try:
                validate_investigation(prior_result, versions, current_version)
                item['retained_previous_result'] = True
                return prior_result, item, time.monotonic()-begin
            except ValueError:
                pass
        return None, item, time.monotonic()-begin


def run(data, root, references, *, model, reasoning, output, timeout_s=720,
        issue_timeout_s=DEFAULT_ISSUE_TIMEOUT_S,
        total_budget_s=DEFAULT_TOTAL_INVESTIGATION_BUDGET_S, max_issues=4,
        refresh=False, rerun=()):
    output.mkdir(parents=True, exist_ok=True)
    if issue_timeout_s <= 0 or total_budget_s <= 0 or max_issues < 0:
        raise ValueError('issue timeout and total investigation budget must be positive; max issues must be nonnegative')
    revisions = {str(p.relative_to(ROOT)): file_digest(p) for p in (
        ROOT/'AGENTS.md', ROOT/'docs/roadmap.md', ROOT/'docs/abti-issues.md',
        ROOT/'docs/design/functional-mapping.md', ROOT/'docs/architecture.md')}
    profile = str(data['benchmark']['config'].get('hybrid_config') or '')
    experiment_path = ROOT/'docs/experiments'/f'{profile}.md'
    if experiment_path.is_file():
        revisions[str(experiment_path.relative_to(ROOT))] = file_digest(experiment_path)
    analysis_sources = sorted((ROOT/'tools/abti').glob('*.py'))
    analysis_revision = digest({p.name: file_digest(p) for p in analysis_sources})
    try:
        git_revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        git_revision = None
    stable_data = {k: v for k, v in data.items() if k not in {'generated_at', 'investigation', 'proposed_issue_register_updates'}}
    evidence_hash = digest(stable_data)
    source_hash = digest({str(p.relative_to(ROOT)): file_digest(p) for base in ('harnesses', 'gca', 'env')
                          for p in sorted((ROOT/base).rglob('*.py'))})
    key = digest([evidence_hash, revisions, analysis_revision, model, reasoning])
    manifest_path = output/'investigation-manifest.json'
    previous = load(manifest_path) or {}
    compatible = (isinstance(previous, dict) and previous.get('fingerprint') == key and
        previous.get('schema_version') == 1 and isinstance(previous.get('stages'), dict) and
        isinstance(previous.get('investigations'), dict))
    previous_classification = load(output/'classification.json')
    versions = roadmap_versions(docs_text := (ROOT/'docs/roadmap.md').read_text(encoding='utf-8'))
    current_version = str((stable_data.get('benchmark', {}).get('config') or {}).get('benchmark_version') or '') or None
    prior_classification_stage = (previous.get('stages') or {}).get('classification', {})
    classification_docs = ('docs/roadmap.md', 'docs/design/functional-mapping.md', 'docs/abti-issues.md')
    prior_revisions = previous.get('roadmap_register_revisions') or {}
    classification_reusable = (not refresh and
        prior_classification_stage.get('status') == 'complete' and
        previous.get('evidence_fingerprint') == evidence_hash and
        all(prior_revisions.get(name) == revisions.get(name) for name in classification_docs) and
        isinstance(previous_classification, dict))
    if previous_classification:
        try:
            validate_classification(previous_classification, versions, current_version)
        except ValueError:
            previous_classification = None
            classification_reusable = False
    manifest = previous if compatible and not refresh else {
        'schema_version': 1, 'run_id': data['benchmark']['config'].get('run_id') or root.name,
        'benchmark_source_revision': data.get('source_revision'), 'analysis_git_revision': git_revision,
        'analysis_revision': analysis_revision, 'roadmap_register_revisions': revisions,
        'source_fingerprint': source_hash, 'evidence_fingerprint': evidence_hash, 'fingerprint': key,
        'stages': ({'classification': prior_classification_stage}
                   if classification_reusable else {}),
        'investigations': dict(previous.get('investigations') or {})}
    regression_summary = []
    for reference in stable_data.get('references', []):
        for game, comparison in reference.get('games', {}).items():
            current, prior = comparison.get('current'), comparison.get('reference')
            if isinstance(current, (int, float)) and isinstance(prior, (int, float)) and current < prior:
                regression_summary.append({'reference': reference.get('reference_label'), 'game': game,
                                           'delta': current - prior, **comparison})
    missing_evidence = [row for row in stable_data.get('checks', [])
                        if row.get('status') == 'INSUFFICIENT_EVIDENCE']
    atomic_json(output/'evidence-package.json', {'schema_version': 1, 'fingerprint': key,
                'data': stable_data, 'regressions': regression_summary, 'missing_evidence': missing_evidence})
    manifest['stages']['deterministic'] = {'status': 'complete', 'output': 'evidence-package.json'}
    atomic_json(manifest_path, manifest)
    docs = {name: (ROOT/name).read_text(encoding='utf-8') for name in revisions if (ROOT/name).is_file()}
    started = time.monotonic()
    classification_path = output/'classification.json'
    classification = (previous_classification if (compatible or classification_reusable) and not refresh and
        manifest['stages'].get('classification', {}).get('status') == 'complete' else None)
    if classification:
        try:
            validate_classification(classification, versions, current_version)
        except ValueError:
            classification = None
    classification_freshness = 'current' if classification is not None else 'unavailable'
    classification_failure = None
    if classification is None:
        stage = manifest['stages'].get('classification', {})
        attempts = stage.get('attempts', 0) + 1
        begin = time.monotonic()
        stage = {'status': 'running', 'attempts': attempts, 'output': 'classification.json'}
        manifest['stages']['classification'] = stage
        atomic_json(manifest_path, manifest)
        try:
            compact_evidence = {
                'run': {**{k: stable_data.get('benchmark', {}).get(k) for k in
                            ('status', 'aggregate_score', 'scoring_coverage', 'config', 'metrics')},
                        'games': {game: {key: row.get(key) for key in ('status', 'raw_score',
                            'normalized_score', 'duration_s', 'model_calls', 'tokens', 'effective_actions',
                            'execution_errors', 'decision_timeouts', 'latency_s')}
                            for game, row in stable_data.get('benchmark', {}).get('games', {}).items()}},
                'checks': [{**{k: row.get(k) for k in ('check_id', 'status', 'severity', 'description',
                           'explanation', 'evidence')},
                           'observed': _compact_metric(row.get('observed'))}
                           for row in stable_data.get('checks', [])],
                'references': stable_data.get('references'),
                'per_game': {game: {k: _compact_metric(row.get(k)) for k in ('episode_id', 'benchmark_metrics',
                    'lifecycle_state_percent', 'lifecycle_transitions', 'active_gameplay_s',
                    'recovery', 'recognized_signatures', 'action_rejections')}
                    for game, row in stable_data.get('per_game', {}).items()},
                'regressions': regression_summary, 'missing_evidence': [row.get('check_id') for row in missing_evidence],
                'functional_diagnostics': _compact_functional_classification(
                    stable_data.get('functional_diagnostics') or {}),
                'component_decision_windows': _classification_decision_windows(stable_data),
                'evidence_package_path': str(output/'evidence-package.json'),
            }
            classifier_docs = {name: docs.get(name, '')[:24000] for name in (
                'docs/roadmap.md', 'docs/design/functional-mapping.md', 'docs/abti-issues.md')}
            prompt = (CLASSIFICATION_GUIDANCE + '\nClassify benchmark findings using the evidence and roadmap. Reuse issue IDs in the register; '
                      'consolidate duplicate causes, distinguish candidate roadmap associations from established dependencies. '
                      'Use only supplied evidence. Return all relevant unresolved and previously observed issues. '
                      'Use exact version labels from the authoritative roadmap, and use Unresolved when no version is supported. '
                      f'Valid roadmap milestone labels are: {", ".join(sorted(versions))}. '
            f'The current benchmark version is {current_version or "unavailable"}; DEFECT target_version may use that exact current version to identify a corrective patch, while roadmap_milestone must remain a roadmap milestone. Set expected_normalized_score_impact to high_potential, medium_potential, low_potential, or unknown based on evidence, not a numeric score estimate. '
                      'Independently judge whether tactical recommendations and CPU actions were appropriate for the actual game state. Inspect action_screenshot_pair.pre_action and post_action images first; these images are linked to the confirmed physical execution and its outcome observation. If either is absent, use the listed missing reasons and mark visual_appropriateness=unclear. Do not infer appropriateness from acceptance, execution success, score change or outcome alone. Distinguish decision quality from whether the physical action caused a later effect. Also review strategic decisions where the evidence supports it. Return up to 24 decision_assessments, balanced across games and CPU/tactical components, only where trace and retained screenshot evidence support a judgment. Include exact event and observation references, pre/post screenshot paths, confidence 0..1, causal_status, visual_appropriateness and visual_evidence_basis. Keep sampled LLM judgments separate from deterministic component totals. Return an empty array when evidence is insufficient. Never modify files or run gameplay.\n' + json.dumps({'evidence': compact_evidence,
                      'roadmap_and_functional_map_and_issue_register': classifier_docs}, ensure_ascii=False))
            stage['context_bytes'] = len(prompt.encode('utf-8'))
            try:
                classification_timeout = max(1.0, min(float(timeout_s),
                    total_budget_s - (time.monotonic() - started) -
                    CONSOLIDATION_RESERVE_S - issue_timeout_s))
                classification = codex_call(prompt, CLASSIFICATION_SCHEMA, model, reasoning,
                    output/'calls'/'classification', classification_timeout)
                classification = validate_and_consolidate_classification(classification, versions, current_version)
            except ValueError as validation_error:
                # Roadmap/schema validation is deterministic. Give the model
                # one bounded correction attempt with the precise rejection;
                # never silently weaken the authoritative version check.
                stage['attempts'] = attempts + 1
                atomic_json(manifest_path, manifest)
                retry_prompt = (prompt + '\nThe previous structured result was rejected by deterministic validation: '
                    + str(validation_error) + '\nCorrect only the invalid classification fields and return the complete '
                    'classification again. Use a valid roadmap milestone; DEFECT target_version may be the exact current benchmark version above, otherwise use a valid roadmap target or Unresolved.')
                classification_timeout = max(1.0, min(float(timeout_s),
                    total_budget_s - (time.monotonic() - started) -
                    CONSOLIDATION_RESERVE_S - issue_timeout_s))
                classification = codex_call(retry_prompt, CLASSIFICATION_SCHEMA, model, reasoning,
                    output/'calls'/'classification-retry-2', classification_timeout)
                classification = validate_and_consolidate_classification(classification, versions, current_version)
            # Keep prior findings as provenance instead of silently replacing
            # evidence when a classifier refines an existing issue.
            history_path = output/'classification-history.json'
            history = load(history_path) or {}
            old_by_id = {row['issue_id']: row for row in (previous_classification or {}).get('issues', [])}
            for issue in classification['issues']:
                old = old_by_id.get(issue['issue_id'])
                if old:
                    record = {'fingerprint': previous.get('fingerprint'), 'evidence': old.get('evidence'),
                              'source': old.get('source'), 'root_cause': old.get('root_cause'),
                              'category': old.get('category'), 'severity': old.get('severity')}
                    rows = history.setdefault(issue['issue_id'], [])
                    if record not in rows:
                        rows.append(record)
            atomic_json(history_path, history)
            atomic_json(classification_path, classification)
            stage['status'] = 'complete'
            classification_freshness = 'current'
        except Exception as exc:
            stage.update(status='failed', error=f'{type(exc).__name__}: {exc}')
            classification_failure = stage['error']
            if previous_classification is not None:
                classification = previous_classification
                classification_freshness = 'retained_stale'
                stage['retained_previous_classification'] = True
            else:
                classification = {'issues': []}
                classification_freshness = 'unavailable'
        stage['duration_s'] = round(time.monotonic()-begin, 3)
        atomic_json(manifest_path, manifest)
    issues = [dict(issue) for issue in classification['issues']]
    functional = stable_data.get('functional_diagnostics') or {}
    impact_rank = {'high_potential': 0, 'medium_potential': 1,
                   'low_potential': 2, 'unknown': 3}
    for issue in issues:
        if issue.get('expected_normalized_score_impact'):
            continue
        functions = set(issue.get('functions') or [])
        function_groups = {'F1': 'G1', 'F2': 'G2', 'F3': 'G2', 'F4': 'G3',
            'F5': 'G3', 'F6': 'G3', 'F7': 'G4', 'F8': 'G5', 'F9': 'G6'}
        groups = {function_groups.get(function, '') for function in functions}
        affected = str(issue.get('affected_games') or '').lower()
        related = [finding for finding in functional.get('prioritized_findings', [])
            if finding.get('group_id') in groups and
            (not affected or str(finding.get('game_id') or '').lower() in affected)]
        issue['expected_normalized_score_impact'] = min(
            (finding.get('expected_normalized_score_impact', 'unknown') for finding in related),
            key=lambda value: impact_rank.get(value, 3), default='unknown')
    previous_items = manifest.get('investigations', {})
    ranked = rank_issues(issues, previous_items=previous_items, rerun=rerun)
    results = {}
    reused_ids = set()
    new_investigation_calls = 0
    investigation_seconds = 0.0
    pending = []
    max_new_calls = max(0, int(max_issues))
    for issue in ranked:
        ident = issue['issue_id']
        file = output/'issues'/f'{ident}.json'
        previous_item = manifest['investigations'].get(ident, {})
        prior_result = load(file)
        source_paths = re.findall(r'(?:harnesses|gca|env|tools)/[A-Za-z0-9_./-]+\.py', issue['source'])
        relevant_sources = {name: file_digest(ROOT/name) for name in sorted(set(source_paths))}
        issue_key = digest([issue, evidence_hash, model, reasoning,
                            relevant_sources if relevant_sources else source_hash])
        cached = (prior_result if previous_item.get('fingerprint') == issue_key and
                  previous_item.get('status') in {'complete', 'incomplete'} else None)
        if cached and ident not in rerun:
            try:
                validate_investigation(cached, versions, current_version)
                results[ident] = cached
                reused_ids.add(ident)
                continue
            except ValueError as exc:
                previous_item = {**previous_item, 'cache_validation_error': str(exc)}
        remaining = total_budget_s - (time.monotonic()-started) - CONSOLIDATION_RESERVE_S
        waves_available = max(0, int(remaining // max(1, issue_timeout_s)))
        call_capacity = min(max_new_calls, waves_available * MAX_PARALLEL_INVESTIGATIONS)
        if len(pending) >= call_capacity:
            prior_status = previous_item.get('status')
            history = list(previous_item.get('attempt_history') or [])
            if not history and prior_status in {'complete', 'incomplete', 'failed', 'timed_out'}:
                history.append({key: previous_item.get(key) for key in
                    ('status', 'duration_s', 'attempts', 'error', 'context_bytes')})
            manifest['investigations'][ident] = {**previous_item, 'status': 'deferred',
                'last_attempt_status': previous_item.get('last_attempt_status') or
                    (prior_status if prior_status in {'complete', 'incomplete', 'failed', 'timed_out'} else None),
                'attempt_history': history,
                'deferred_reason': 'issue_call_limit' if len(pending) >= max_new_calls else 'total_time_budget',
                'fingerprint': issue_key}
            atomic_json(manifest_path, manifest)
            continue
        item = {'status': 'running', 'attempts': previous_item.get('attempts', 0)+1,
                'output': f'issues/{ident}.json', 'fingerprint': issue_key,
                'attempt_history': list(previous_item.get('attempt_history') or [])}
        if not item['attempt_history'] and previous_item.get('status') in {
                'complete', 'incomplete', 'failed', 'timed_out'}:
            item['attempt_history'].append({key: previous_item.get(key) for key in
                ('status', 'duration_s', 'attempts', 'error', 'context_bytes')})
        issue_context = _issue_evidence_context(stable_data, root, issue)
        prompt = ('Investigate this one issue read-only. Inspect only directly relevant trace intervals, '
                  'screenshots and implementation. Do not modify files or run gameplay. Resolve exactly the '
                  'investigation_question; avoid re-summarizing unrelated benchmark statistics. Report evidence, '
                  'root cause confidence, concrete correction and measurable acceptance. Retain useful partial '
                  'results. From the supplied component_decision_windows, return at most 24 semantic decision_assessments only where screenshot and trace evidence supports a judgment. For CPU/tactical decisions inspect the exact pre_action and post_action images in action_screenshot_pair; report visual_appropriateness and visual_evidence_basis separately from causal outcome. If either image is absent, mark appropriateness unclear. Cite exact event IDs, observation IDs and screenshot paths from supplied artifacts. A failed result is not automatically an erroneous decision; score deltas alone are association, not causality. Use inconclusive when evidence is insufficient and state causal_status as demonstrated, associated or unresolved. Do not claim evidence you did not inspect. '
                  f'Mark incomplete if confirmation is unavailable. Current benchmark version: {current_version or "unavailable"}. For a DEFECT, updated_classification.target_version may use that exact version for a current corrective patch; roadmap_milestone must be an authoritative roadmap label. Return updated_classification as a structured object with category, severity, functions, roadmap_milestone, target_version, blocks_progression and justification; use Unresolved when no supported association exists. A proposal never changes the persistent register.\n' + json.dumps({'issue': issue,
                  'artifact_root': str(root), 'reference_roots': [str(p) for p in references],
                  'prior_investigation': _compact_prior_investigation(prior_result),
                  'register_evidence': _registered_issue_excerpt(docs.get('docs/abti-issues.md', ''), ident),
                  'issue_evidence': issue_context}, ensure_ascii=False))
        if len(prompt.encode('utf-8')) > MAX_INVESTIGATION_PROMPT_BYTES:
            item.update({'status': 'deferred', 'context_bytes': len(prompt.encode('utf-8')),
                'deferred_reason': 'context_budget'})
            manifest['investigations'][ident] = item
            atomic_json(manifest_path, manifest)
            continue
        item['context_bytes'] = len(prompt.encode('utf-8'))
        manifest['investigations'][ident] = item
        pending.append({'issue': issue, 'ident': ident, 'file': file,
            'previous_item': item, 'prior_result': prior_result, 'issue_key': issue_key,
            'prompt': prompt, 'complexity': min(4.0, 1.0 +
                __import__('math').log2(max(1, len(issue_context.get('traces', [])) +
                    len(issue_context.get('screenshots', [])))))})
        atomic_json(manifest_path, manifest)

    remaining = max(0.0, total_budget_s - (time.monotonic()-started) - CONSOLIDATION_RESERVE_S)
    complexity = {row['ident']: row['complexity'] for row in pending}
    timeout_allocations = allocate_issue_timeouts(
        [row['issue'] for row in pending], complexity,
        available_s=remaining, max_call_s=issue_timeout_s)
    if pending and remaining > 0:
        new_investigation_calls = len(pending)
        jobs = []
        for row in pending:
            timeout = timeout_allocations[row['ident']]
            kwargs = {'issue': row['issue'], 'prompt': row['prompt'],
                'prior_result': row['prior_result'], 'previous_item': row['previous_item'],
                'versions': versions, 'current_version': current_version,
                'model': model, 'reasoning': reasoning,
                'output': output, 'timeout_s': timeout}
            row['previous_item']['allocated_timeout_s'] = timeout
            manifest['investigations'][row['ident']]['allocated_timeout_s'] = timeout
            jobs.append((row, _investigate_issue_worker, (), kwargs))
        atomic_json(manifest_path, manifest)
        for row, result in run_parallel_jobs(jobs, max_workers=MAX_PARALLEL_INVESTIGATIONS):
            try:
                response, item, elapsed = result
            except Exception as exc:
                response = None
                elapsed = 0.0
                item = {**row['previous_item'], 'status': 'failed',
                        'last_attempt_status': 'failed',
                        'error': f'{type(exc).__name__}: {exc}'}
            item['duration_s'] = round(elapsed, 3)
            item.setdefault('attempt_history', []).append({key: item.get(key) for key in
                ('status', 'duration_s', 'attempts', 'error', 'context_bytes')})
            if response is not None:
                results[row['ident']] = response
            manifest['investigations'][row['ident']] = item
            investigation_seconds += elapsed
            atomic_json(manifest_path, manifest)
    all_issues = []
    for issue in issues:
        issue = dict(issue)
        issue['classification_evidence'] = issue.get('evidence')
        issue['classification_source'] = issue.get('source')
        issue['classification_root_cause'] = issue.get('root_cause')
        class_history = (load(output/'classification-history.json') or {}).get(issue['issue_id'], [])
        if class_history:
            issue['classification_history'] = class_history
        issue['registered_issue_evidence'] = _registered_issue_excerpt(
            docs.get('docs/abti-issues.md', ''), issue['issue_id'])
        result = results.get(issue['issue_id'])
        if result:
            for key in ('confirmed_evidence', 'root_cause', 'confidence', 'source', 'correction', 'test',
                        'acceptance', 'updated_classification', 'uncertainties'):
                if result.get(key):
                    issue[key] = result[key]
        history_path = output/'issues'/f"{issue['issue_id']}.history.json"
        history = load(history_path) or []
        if history:
            issue['investigation_history'] = history
        issue['investigation_status'] = manifest['investigations'].get(issue['issue_id'], {}).get('status',
            'not_required' if not issue['needs_investigation'] else 'deferred')
        all_issues.append(issue)
    relevant_ids = {issue['issue_id'] for issue in ranked}
    statuses = [manifest['investigations'].get(ident, {}).get('status', 'deferred') for ident in relevant_ids]
    counts = {s: statuses.count(s) for s in ('complete', 'incomplete', 'failed', 'timed_out', 'deferred')}
    counts['unnecessary'] = sum(not issue['needs_investigation'] for issue in issues)
    attempt_counts = {s: 0 for s in ('complete', 'incomplete', 'failed', 'timed_out')}
    cumulative_investigation_seconds = 0.0
    total_recorded_issue_calls = 0
    for ident in relevant_ids:
        item = manifest['investigations'].get(ident, {})
        history = item.get('attempt_history') or []
        if history:
            total_recorded_issue_calls += len(history)
            for attempt in history:
                cumulative_investigation_seconds += float(attempt.get('duration_s') or 0)
                if attempt.get('status') in attempt_counts:
                    attempt_counts[attempt['status']] += 1
        elif item.get('last_attempt_status') in attempt_counts:
            attempt_counts[item['last_attempt_status']] += 1
            cumulative_investigation_seconds += float(item.get('duration_s') or 0)
            total_recorded_issue_calls += int(item.get('attempts') or 1)
    status = ('limited' if any(s != 'complete' for s in statuses) or classification_failure else 'complete')
    result = {'status': status, 'current_version': data['benchmark']['config'].get('benchmark_version'),
        'issues': all_issues, 'issue_count': len(all_issues),
        'decision_assessments': list((classification or {}).get('decision_assessments') or []),
        'actionable_improvement_count': sum(all(i.get(k) for k in ('correction', 'test', 'acceptance')) for i in all_issues),
        'investigation_counts': counts,
        'investigation_attempt_counts': attempt_counts,
        'total_recorded_issue_calls': total_recorded_issue_calls,
        'investigation_details': {ident: item for ident, item in manifest['investigations'].items() if ident in relevant_ids},
        'classification_freshness': classification_freshness,
        'classification_failure': classification_failure,
        'classification_duration_s': manifest['stages'].get('classification', {}).get('duration_s', 0),
        'issue_timeout_s': issue_timeout_s,
        'investigation_duration_s': round(investigation_seconds, 3),
        'cumulative_investigation_duration_s': round(cumulative_investigation_seconds, 3),
        'new_investigation_calls': new_investigation_calls,
        'parallel_investigation_workers': min(MAX_PARALLEL_INVESTIGATIONS, new_investigation_calls),
        'investigation_timeout_allocations_s': {
            row['ident']: timeout_allocations.get(row['ident']) for row in pending},
        'reused_investigations': len(reused_ids),
        'remaining_total_budget_s': max(0.0, round(total_budget_s-(time.monotonic()-started), 3)),
        'trace_analysis': 'See classified issues and individual investigation records.',
        'evidence_limitations': [], 'failure_reason': classification_failure,
        'duration_s': round(time.monotonic()-started, 3)}
    manifest['stages']['investigations'] = {'status': status, 'count': len(statuses),
        'parallel_workers': result['parallel_investigation_workers'],
        'timeout_allocations_s': result['investigation_timeout_allocations_s']}
    manifest['stages']['consolidation'] = {'status': 'complete', 'output': 'consolidated.json'}
    manifest['budget'] = {
        'total_limit_s': total_budget_s, 'classification_timeout_s': timeout_s,
        'per_issue_timeout_s': issue_timeout_s,
        'new_issue_call_limit': max_issues, 'new_issue_calls': new_investigation_calls,
        'parallel_workers': result['parallel_investigation_workers'],
        'consolidation_reserve_s': CONSOLIDATION_RESERVE_S,
        'issue_timeout_allocations_s': result['investigation_timeout_allocations_s'],
        'reused_investigations': len(reused_ids),
        'total_recorded_issue_calls': result['total_recorded_issue_calls'],
        'classification_duration_s': result['classification_duration_s'],
        'investigation_duration_s': result['investigation_duration_s'],
        'cumulative_investigation_duration_s': result['cumulative_investigation_duration_s'],
        'elapsed_s': result['duration_s'],
        'remaining_s': result['remaining_total_budget_s'],
    }
    atomic_json(output/'consolidated.json', result)
    atomic_json(manifest_path, manifest)
    return result
