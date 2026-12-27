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
MAX_CLASSIFICATION_IMAGES = 24
MAX_INVESTIGATION_PROMPT_BYTES = 800_000
DEFAULT_MODEL_CONTEXT_TOKENS = 65_536
MAX_INVESTIGATION_INPUT_TOKENS = 16_000
ISSUE_EVIDENCE_CONTEXT_VERSION = 2
MIN_INVESTIGATION_TIMEOUT_S = 90
DEFAULT_ISSUE_TIMEOUT_S = 200
DEFAULT_TOTAL_INVESTIGATION_BUDGET_S = 1500
CONSOLIDATION_RESERVE_S = 30
CATEGORIES = {'DEFECT', 'CAPABILITY_GAP', 'ROADMAP', 'OPTIMIZATION', 'INVESTIGATION'}
SEVERITIES = {'critical', 'high', 'medium', 'low'}
CLASSIFICATION_GUIDANCE = (
    "Classify by observed cause. An implemented capability behaves incorrectly when it violates its contract "
    "or loses supported evidence; for a confirmed enabled-capability defect, recommend a correction to the "
    "current implementation version. Use OPTIMIZATION for optimization opportunities when an enabled and "
    "implemented capability operates correctly but remains less effective than it could be. Use ROADMAP only "
    "when the necessary capability is not implemented and explicitly planned for a future milestone, and only "
    "for genuinely unimplemented capability. Do not classify a functional defect in an implemented component "
    "as a future-roadmap item merely because related functionality is planned later. CAPABILITY_GAP is not the "
    "disposition for a failed enabled implementation when a current correction or optimization applies. "
    "INVESTIGATION means evidence does not establish the cause. "
    "Rank issues by expected normalized-score improvement first, then evidence strength, frequency, "
    "progression impact, severity and regression risk. Completed investigations must cite exact trace "
    "event or observation IDs and repository-relative source files plus function or line references."
)


def model_input_token_budget(model, *, cache_path=None):
    """Return a conservative per-investigation input budget for a Codex model.

    Codex publishes model context metadata in its local model cache. Use the
    selected model's effective context and truncation policy when available;
    otherwise fall back to a deliberately conservative window. Reserve most of
    the context for system instructions, reasoning and the structured result.
    """
    if cache_path is None:
        codex_home = Path(os.environ.get('CODEX_HOME', Path.home() / '.codex'))
        cache_path = codex_home / 'models_cache.json'
    metadata = {}
    try:
        cached = json.loads(Path(cache_path).read_text(encoding='utf-8'))
        for item in cached.get('models', []):
            if str(item.get('slug', '')).casefold() == str(model).casefold():
                metadata = item
                break
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    window = metadata.get('context_window') or DEFAULT_MODEL_CONTEXT_TOKENS
    try:
        window = max(1, int(window))
    except (TypeError, ValueError):
        window = DEFAULT_MODEL_CONTEXT_TOKENS
    try:
        effective = float(metadata.get('effective_context_window_percent', 85)) / 100
    except (TypeError, ValueError):
        effective = 0.85
    effective = min(1.0, max(0.25, effective))
    budget = min(MAX_INVESTIGATION_INPUT_TOKENS, int(window * effective * 0.12))
    policy = metadata.get('truncation_policy') or {}
    if policy.get('mode') == 'tokens':
        try:
            # Leave 20% headroom below the CLI truncation limit.
            budget = min(budget, int(int(policy['limit']) * 0.8))
        except (KeyError, TypeError, ValueError):
            pass
    return max(1, budget)


def estimate_prompt_tokens(prompt):
    """Conservative tokenizer-independent estimate for preflight budgeting."""
    size = len(prompt.encode('utf-8'))
    return (size + 2) // 3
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


def _issue_identity(issue):
    """Identity that survives evidence refresh but not issue-ID reuse."""
    return digest({key: str(issue.get(key) or "").strip().casefold()
        for key in ("issue_id", "title", "category", "source")})


def _prior_result_matches_issue(previous_item, issue, issue_key):
    if previous_item.get("fingerprint") == issue_key:
        return True
    identity = previous_item.get("issue_identity")
    return bool(identity and identity == _issue_identity(issue))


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
    return sorted((issue for issue in issues if issue.get('needs_investigation') or
                   issue.get('issue_id') in rerun),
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


def _child(queue, prompt, schema, model, reasoning, directory, timeout, images=()):
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        os.setsid()
        session = CodexSession(root=ROOT, run_dir=directory, model=model, reasoning_effort=reasoning,
                               turn_timeout_s=timeout, record_events=True, wait_for_usage_limit=False)
        preflight = session.readonly_sandbox_preflight()
        if preflight.get('status') != 'available':
            raise RuntimeError(f"read-only sandbox unavailable: {preflight.get('error', preflight)}")
        queue.put(('ok', session.turn(prompt, schema, sandbox='read-only', images=images)))
    except BaseException as exc:
        queue.put(('error', f'{type(exc).__name__}: {exc}'))


def codex_call(prompt, schema, model, reasoning, directory, timeout, *, images=()):
    # A worker process gives each call a wall-clock limit even if Codex streams output.
    ctx = multiprocessing.get_context('fork')
    queue = ctx.Queue()
    worker = ctx.Process(target=_child, args=(queue, prompt, schema, model, reasoning,
                                             directory, timeout, tuple(images)))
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
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:-]{0,79}', ident):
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


def _issue_artifact_slug(issue_id):
    """Return a portable path component while preserving namespaced issue IDs."""
    return str(issue_id).replace(':', '~3A')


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
        labelled_reference = re.search(
            r'\b(?:event(?:_id)?|observation(?:_id)?)\s*[:=]\s*[A-Za-z0-9_:-]+', evidence, re.I)
        exact_identifier = re.search(r'\b[0-9a-f]{32}\b', evidence, re.I)
        if not (labelled_reference or exact_identifier):
            raise ValueError('completed investigation lacks an exact trace event or observation reference')
        source = value['source']
        explicit_source_ref = re.search(
            r'\b(?:harnesses|gca|env|tools)/[A-Za-z0-9_./-]+\.py'
            r'(?::\d+|::[A-Za-z_][A-Za-z0-9_.]*|:[A-Za-z_][A-Za-z0-9_.]*)', source)
        contextual_source_ref = False
        for match in re.finditer(r'\b(?:harnesses|gca|env|tools)/[A-Za-z0-9_./-]+\.py\b', source):
            context = source[max(0, match.start() - 160):min(len(source), match.end() + 160)]
            if re.search(r'`[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*`|\bfunction\s+[A-Za-z_]\w*', context):
                contextual_source_ref = True
                break
        if not explicit_source_ref and not contextual_source_ref:
            raise ValueError('completed investigation lacks a repository source reference with a function or line')
        if value['root_cause'].strip().lower() in {'unknown', 'unavailable', 'not established', 'cause', 'tbd'}:
            raise ValueError('completed investigation lacks a confirmed root cause')
        if len(value['correction'].split()) < 5:
            raise ValueError('completed investigation lacks a concrete corrective action')


def _validated_saved_completion(response, versions, current_version=None):
    """Return a saved structured completion only when its full contract validates."""
    if not isinstance(response, dict) or response.get('status') != 'complete':
        return None
    try:
        validate_investigation(response, versions, current_version)
    except (TypeError, ValueError):
        return None
    return response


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


def _merge_decision_assessments(primary, fallback):
    """Keep the strongest assessment per decision when classification is retried."""
    merged = {}
    for row in list(fallback or []) + list(primary or []):
        if not isinstance(row, dict):
            continue
        key = (row.get('game_id'), row.get('event_id'), row.get('observation_id'), row.get('component'))
        previous = merged.get(key)
        if previous is None:
            merged[key] = row
            continue
        previous_visual = previous.get('visual_appropriateness') in {'appropriate', 'inappropriate'}
        current_visual = row.get('visual_appropriateness') in {'appropriate', 'inappropriate'}
        if current_visual and not previous_visual:
            merged[key] = row
        elif current_visual == previous_visual and float(row.get('confidence') or 0) >= float(
                previous.get('confidence') or 0):
            merged[key] = row
    return list(merged.values())[:24]


def _registered_issue_excerpt(register, issue_id):
    heading = re.search(rf'^##\s+{re.escape(issue_id)}\b', register, flags=re.MULTILINE)
    if heading:
        end = re.search(r'^##\s+', register[heading.end():], flags=re.MULTILINE)
        stop = heading.end() + end.start() if end else len(register)
        return register[heading.start():stop].strip()

    # The active issue register is a Markdown table. Match the complete ID in
    # the first cell so an ID such as V81-05 cannot also match V81-050.
    lines = register.splitlines()
    for index, line in enumerate(lines):
        cells = line.strip().split('|')
        if len(cells) < 3:
            continue
        first_cell = cells[1].strip()
        if re.fullmatch(rf'{re.escape(issue_id)}(?:\s*·.*)?', first_cell):
            start = index
            if index >= 2 and '| Issue |' in lines[index - 2]:
                start = index - 2
            return '\n'.join(lines[start:index + 1]).strip()
    return ''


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
        'model.request.created': {'request_id', 'observation_id', 'request_type', 'model_id',
            'state', 'request_started_monotonic_s', 'source_observation_index'},
        'model.response': {'request_id', 'observation_id', 'state', 'latency_s', 'error',
            'request_type', 'model_id', 'usage', 'provider_usage', 'proposal_valid',
            'proposal_empty', 'proposal_disposition', 'validation', 'response_arrived_monotonic_s'},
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


def _compact_issue_value(value, *, depth=0):
    """Bound nested diagnostics without dropping their counts or provenance."""
    if depth >= 4:
        if isinstance(value, (dict, list, str)):
            return {'omitted_type': type(value).__name__, 'item_count': len(value)}
        return value
    if isinstance(value, str):
        return value if len(value) <= 320 else value[:320] + f'… [{len(value)} chars]'
    if isinstance(value, list):
        return {'count': len(value), 'samples': [
            _compact_issue_value(item, depth=depth + 1) for item in value[:3]]}
    if isinstance(value, dict):
        keys = list(value)
        selected = {key: _compact_issue_value(value[key], depth=depth + 1)
                    for key in keys[:14]}
        if len(keys) > 14:
            selected['_omitted_key_count'] = len(keys) - 14
        return selected
    return value


def _issue_functional_groups(issue):
    """Infer only the G1-G6 areas directly named by the issue."""
    text = ' '.join(str(issue.get(key) or '') for key in
        ('title', 'evidence', 'root_cause', 'investigation_question', 'source')).lower()
    groups = {f'G{number}' for number in re.findall(r'\bG([1-6])\b', text)}
    function_groups = {'F1': 'G1', 'F2': 'G2', 'F3': 'G2', 'F4': 'G3',
        'F5': 'G3', 'F6': 'G3', 'F7': 'G4', 'F8': 'G5', 'F9': 'G6'}
    groups.update(function_groups[function] for function in issue.get('functions', [])
                  if function in function_groups)
    if not groups:
        if any(term in text for term in ('objective', 'initialization', 'guidance')):
            groups.add('G1')
        if any(term in text for term in ('reward', 'indicator', 'progress', 'attribution')):
            groups.update(('G5', 'G6'))
        if any(term in text for term in ('lifecycle', 'player identity', 'spatial')):
            groups.add('G2')
        if any(term in text for term in ('action', 'macro', 'execution', 'controller')):
            groups.add('G4')
    return groups


def _compact_decision_window(window):
    keys = ('game_id', 'episode_id', 'classification', 'reason', 'observation_id',
            'component', 'screenshot_ref')
    compact = {key: window.get(key) for key in keys if window.get(key) is not None}
    pair = window.get('action_screenshot_pair')
    if isinstance(pair, dict):
        compact['action_screenshot_pair'] = {key: value for key, value in pair.items()
            if key in {'pre_action', 'post_action', 'pre_action_ref', 'post_action_ref',
                       'execution_id', 'trial_id', 'missing_reasons'} and
               isinstance(value, (str, int, float, bool, type(None)))}
    events = window.get('events') or []
    compact['events'] = [_compact_trace_event(event) for event in events[:5]
                         if isinstance(event, dict)]
    return compact


def _trace_retrieval_reference(path, root, episode_name):
    """Register a logical trace and its manifest-resolved physical artifacts."""
    from .analysis import ArtifactReadError, _artifact_candidates, _published_entry

    root = Path(root)
    candidates = _artifact_candidates(path)
    if not candidates:
        return None
    reference = {
        'episode': episode_name,
        'trace': str(path.relative_to(root)),
        'reader': 'tools.abti.analysis._read_jsonl',
    }
    try:
        published = _published_entry(path)
    except ArtifactReadError as exc:
        published = None
        reference['manifest_resolution_error'] = str(exc)
    if published:
        manifest_root, row = published
        manifest_path = manifest_root / 'raw-evidence-manifest.json'
        reference['manifest'] = str(manifest_path.relative_to(root))
        reference['sha256'] = row.get('sha256')
    else:
        reference['manifest'] = None
    resolved_files = []
    for candidate in candidates:
        try:
            resolved_files.append(str(candidate.relative_to(root)))
        except ValueError:
            continue
    reference['resolved_files'] = resolved_files[:16]
    reference['resolved_file_count'] = len(resolved_files)
    if len(resolved_files) > 16:
        reference['omitted_resolved_file_count'] = len(resolved_files) - 16
    reference['encoding'] = ('gzip_multipart' if len(candidates) > 1 else
        'gzip' if candidates[0] != path or candidates[0].name.endswith('.gz') else 'plain')
    return reference


def _issue_evidence_context(data, root, issue, *, max_trace_events=12,
                            max_windows=2, include_source_excerpt=True):
    games = [part.strip() for part in re.split(r'[,;]', issue.get('affected_games', '')) if part.strip()]
    if any(item.lower() in {'all', 'all four games'} for item in games):
        games = list((data.get('per_game') or {}).keys())
    normalize = lambda value: re.sub(r'[^a-z0-9]+', '', value.lower())
    wanted = {normalize(game) for game in games}
    game_rows = {game: row for game, row in (data.get('per_game') or {}).items()
                 if not wanted or normalize(game) in wanted or
                 any(token in normalize(game) or normalize(game) in token for token in wanted)}
    groups = _issue_functional_groups(issue)
    issue_text = ' '.join(str(issue.get(key) or '') for key in
        ('title', 'evidence', 'investigation_question', 'root_cause'))
    explicit_check_ids = set(re.findall(r'\b[A-Z]{1,5}-\d{1,3}\b', issue_text))
    check_groups = (
        (('F1-', 'E-04', 'E-05'), 'G1'),
        (('F2-', 'S-'), 'G2'),
        (('F3-', 'F4-', 'F5-', 'F6-'), 'G3'),
        (('F7-', 'R-'), 'G4'),
        (('F8-', 'V82-05', 'V82-06', 'V82-07', 'E-06'), 'G5'),
        (('F9-', 'V82-08', 'V82-09', 'V82-10'), 'G6'),
    )
    checks = []
    for check in data.get('checks', []):
        ident = str(check.get('check_id') or '')
        check_group = next((group for prefixes, group in check_groups
                            if ident.startswith(prefixes)), None)
        if ((ident in explicit_check_ids or check_group in groups) and
                check.get('status') in {'FAIL', 'WARNING', 'INSUFFICIENT_EVIDENCE'}):
            result = {key: check.get(key) for key in
                ('check_id', 'status', 'severity', 'description', 'explanation', 'evidence')
                if check.get(key) is not None}
            if check.get('observed') is not None:
                result['observed_summary'] = _compact_issue_value(check['observed'])
            checks.append(result)
    checks.sort(key=lambda check: (check.get('check_id') not in explicit_check_ids,
        {'FAIL': 0, 'WARNING': 1, 'INSUFFICIENT_EVIDENCE': 2}.get(check.get('status'), 3),
        check.get('check_id', '')))
    evidence_text = issue.get('evidence', '') + ' ' + issue.get('source', '')
    terms = set(re.findall(r'[a-z0-9_-]{4,}',
        (str(issue.get('title') or '') + ' ' +
         str(issue.get('investigation_question') or '')).lower()))
    terms -= {'this', 'that', 'with', 'from', 'which', 'where', 'when', 'does',
              'each', 'before', 'after', 'current', 'actual', 'using', 'into',
              'through', 'between', 'their', 'there', 'have', 'were'}
    ids = set(re.findall(r'\b[0-9a-f]{32}\b', evidence_text, flags=re.I))
    functional = data.get('functional_diagnostics') or {}
    finding_text = evidence_text.lower()
    findings = [finding for finding in functional.get('prioritized_findings', [])
        if (finding.get('finding_id', '').lower() in finding_text or
            (finding.get('group_id') in groups and
             (not wanted or normalize(finding.get('game_id', '')) in wanted)))]
    for finding in findings:
        for ref in finding.get('evidence_references', []):
            if re.fullmatch(r'[0-9a-f]{32}', str(ref), flags=re.I):
                ids.add(ref)
    observation_numbers = list(dict.fromkeys(int(value) for value in re.findall(
        r'(?:observation[_:-])0*(\d+)', evidence_text, flags=re.I)))
    observation_number_set = set(observation_numbers)
    traces, screenshots = [], []
    trace_event_counts = {}
    related_event_types = set()
    if 'G1' in groups:
        related_event_types.update({'objective.initialized', 'strategy.guidance_influence',
            'strategy.state_modified', 'objective.updated'})
    if groups.intersection({'G5', 'G6'}):
        related_event_types.update({'reward.objective_event', 'learning.objective_reward',
            'reward.indicator_measurement', 'reward.measurement_skipped',
            'learning.action_trial', 'input.dispatched', 'action.execution_feedback'})
    if 'G2' in groups:
        related_event_types.update({'lifecycle.transition', 'spatial.world_state',
            'visual.entity_track', 'input.dispatched'})
    if groups.intersection({'G3', 'G4'}):
        related_event_types.update({'agent.decision', 'input.dispatched',
            'action.execution_feedback', 'action.effect_observed', 'learning.action_trial'})
    episode_root = Path(root) / 'episodes'
    episode_refs = []
    if episode_root.is_dir():
        from .analysis import _read_jsonl

        for episode in sorted(p for p in episode_root.iterdir() if p.is_dir()):
            if wanted and not any(game in normalize(episode.name) or
                                  normalize(episode.name) in game for game in wanted):
                continue
            path = episode/'trace.jsonl'
            trace_reference = _trace_retrieval_reference(path, root, episode.name)
            if trace_reference:
                episode_refs.append(trace_reference)
            try:
                # Use the same gzip, multipart and manifest-integrity reader as
                # deterministic analysis. Import lazily to avoid the module
                # initialization cycle (analysis owns this staged workflow).
                rows, read_errors = _read_jsonl(path)
                if read_errors:
                    traces.append({'episode': episode.name, 'artifact_errors': read_errors[:8]})
            except (OSError, ValueError, json.JSONDecodeError):
                continue
            screenshot_by_observation = {}
            for row in rows:
                payload = row.get('payload') or {}
                if row.get('event_type') == 'observation.available':
                    observation_id = payload.get('observation_id')
                    image_ref = payload.get('screenshot')
                    if observation_id and isinstance(image_ref, str):
                        screenshot_by_observation[observation_id] = image_ref
            matched = []
            referenced_matches = []
            related_counts = {}
            related_indexes = {}
            for index, row in enumerate(rows):
                text = json.dumps(row, ensure_ascii=False).lower()
                kind = row.get('event_type', 'unknown')
                if kind in related_event_types:
                    related_counts[kind] = related_counts.get(kind, 0) + 1
                    samples = related_indexes.setdefault(kind, [])
                    if len(samples) < 2:
                        samples.append(index)
                    else:
                        samples[-1] = index
                event_referenced = row.get('event_id') in ids
                observation_referenced = bool(observation_number_set and any(
                    int(n) in observation_number_set for n in
                    re.findall(r'(?:observation[_:-])0*(\d+)', text, flags=re.I)))
                if event_referenced or observation_referenced:
                    referenced_matches.append(index)
                    matched.append(index)
                elif not (ids or observation_numbers) and (kind in {
                        'visual.rejection_detected', 'visual.rejection_unattributed', 'visual.penalty_applied',
                        'lifecycle.transition', 'agent.decision', 'input.dispatched', 'model.response'}
                        and any(term in text for term in terms)):
                    matched.append(index)
            def surrounding(indices):
                ordered = []
                for index in indices:
                    for candidate in (index, index - 1, index + 1):
                        if 0 <= candidate < len(rows) and candidate not in ordered:
                            ordered.append(candidate)
                return ordered

            referenced_context = surrounding(referenced_matches)
            remaining_context = [index for index in surrounding(matched)
                                 if index not in referenced_context]
            preferred_types = ('reward.objective_event', 'learning.objective_reward',
                'reward.indicator_measurement', 'reward.measurement_skipped',
                'learning.action_trial', 'input.dispatched', 'action.execution_feedback',
                'objective.initialized', 'strategy.guidance_influence',
                'lifecycle.transition', 'spatial.world_state', 'agent.decision')
            representative_indices = [index for kind in preferred_types
                for index in related_indexes.get(kind, [])]
            other_indices = [index for kind, samples in related_indexes.items()
                             if kind not in preferred_types for index in samples]
            indices = list(dict.fromkeys(referenced_context + representative_indices +
                                         remaining_context + other_indices))
            seen_event_ids = set()
            for kind, count in related_counts.items():
                trace_event_counts[kind] = trace_event_counts.get(kind, 0) + count
            for index in matched:
                kind = rows[index].get('event_type', 'unknown')
                if kind not in related_event_types:
                    trace_event_counts[kind] = trace_event_counts.get(kind, 0) + 1
            for index in indices[:max_trace_events]:
                event_id = rows[index].get('event_id')
                if event_id and event_id in seen_event_ids:
                    continue
                seen_event_ids.add(event_id)
                traces.append({'episode': episode.name, 'line': index + 1,
                               'event': _compact_trace_event(rows[index])})
                event = rows[index]
                evidence_payload = event.get('payload') or {}
                observation_id = evidence_payload.get('observation_id')
                if observation_id in screenshot_by_observation:
                    image_ref = screenshot_by_observation[observation_id]
                    candidate = Path(root) / image_ref if image_ref.startswith('episodes/') else episode / image_ref
                    if candidate.is_file():
                        screenshots.append(str(candidate.relative_to(Path(root))))
                image_ref = (evidence_payload.get('path') if
                    event.get('event_type') == 'evidence.screenshot_retained' else
                    evidence_payload.get('screenshot'))
                if isinstance(image_ref, str):
                    candidate = Path(root) / image_ref if image_ref.startswith('episodes/') else episode / image_ref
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
        source_text = issue.get('source', '')
        funcs = re.findall(r'::([A-Za-z_]\w*)', source_text)
        funcs.extend(re.findall(chr(96) + r'([A-Za-z_]\w*)' + chr(96), source_text))
        lines = content.splitlines()
        selected = set()
        matched_functions = []
        for func in funcs:
            definition = next((line_no for line_no, line in enumerate(lines)
                if re.search(rf'\b(?:async\s+)?def\s+{re.escape(func)}\b', line)), None)
            if definition is not None:
                matched_functions.append(func)
                if include_source_excerpt:
                    selected.update(range(definition, min(len(lines), definition + 18)))
        reference = {'path': name, 'functions': matched_functions}
        if include_source_excerpt and selected:
            reference['excerpt'] = chr(10).join(
                f'{i+1}: {lines[i]}' for i in sorted(selected)[:36])
        source_context.append(reference)
    windows = [window for window in data.get('component_trace_windows', [])
        if not wanted or normalize(window.get('game_id', '')) in wanted or
        any(normalize(game) in normalize(window.get('game_id', '')) for game in games)]
    if groups and not groups.intersection({'G2', 'G3', 'G4'}):
        windows = []
    windows.sort(key=lambda row: (not bool(row.get('screenshot_ref')),
        row.get('classification') not in {'erroneous', 'ineffective'},
        row.get('game_id', ''), row.get('observation_id', '')))
    compact_groups = _compact_functional_classification({'per_game': game_rows})
    compact_findings = [{key: _compact_issue_value(finding.get(key)) for key in
        ('finding_id', 'group_id', 'game_id', 'status', 'priority', 'frequency',
         'root_cause_key', 'evidence_references', 'recommended_action') if key in finding}
        for finding in findings[:4]]
    artifact_refs = [
        {'kind': 'deterministic_analysis', 'path': 'abti/deterministic-evidence.json'},
        {'kind': 'analysis', 'path': 'abti/analysis.json'},
        {'kind': 'episode_traces', 'items': episode_refs[:8]},
        {'kind': 'screenshots', 'paths': sorted(set(screenshots))[:12]},
        {'kind': 'source_files', 'items': source_context},
    ]
    return {'functional_groups': sorted(groups),
            'per_game_metrics': compact_groups,
            'functional_findings': compact_findings,
            'relevant_checks': checks[:8],
            'trace_event_summary': [{'event_type': kind, 'matched_count': count}
                for kind, count in sorted(trace_event_counts.items())],
            'trace_events': traces[:max_trace_events],
            'screenshots': sorted(set(screenshots))[:12],
            'component_decision_windows': [_compact_decision_window(window)
                for window in windows[:max_windows]],
            'source_references': source_context,
            'artifact_references': artifact_refs}


def _classification_decision_windows(data, limit=24):
    """Compact sampled weak decisions with retained screenshots for Stage 2 review."""
    windows = []
    relevant = {'agent.decision', 'cpu.action_selection', 'cpu.dynamic_candidate_evaluation',
        'cpu.dynamic_candidate_pool', 'behavior.lifecycle', 'input.dispatched', 'action.execution_feedback',
        'action.effect_observed', 'learning.action_trial', 'reward.objective_event',
        'learning.objective_reward', 'evaluator.score', 'observation.available'}
    payload_keys = {'request_id', 'candidate_id', 'trial_id', 'execution_id', 'owner',
        'component', 'action', 'selected_action', 'actual_action', 'intended_effect',
        'expected_effect', 'observed_effect', 'state', 'reason', 'status', 'valid',
        'accepted', 'rejection_reason', 'score', 'current_score', 'best_score',
        'observation_id', 'source_observation_id', 'target', 'goal', 'recommendation',
        'decision', 'response_mode', 'execution_mode', 'latency_s', 'duration_s',
        'behavior_type', 'behavior_objective', 'behavior_objective_id', 'target_id',
        'candidate_scores', 'eligible', 'score_components', 'selection_rationale',
        'candidate_key', 'behavior_metadata', 'applicability', 'candidate_count',
        'behavior_candidate_count', 'behavior_candidates', 'candidates', 'added'}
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
            'behavior_type', 'behavior', 'behavior_selected_by_cpu', 'candidate_ids',
            'screenshot_ref', 'screenshot_context', 'action_screenshot_pair')}
            | {'events': compact_events})
    windows.sort(key=lambda row: (not bool(row.get('screenshot_ref')),
        not bool(row.get('behavior_selected_by_cpu')),
        row.get('classification') not in {'erroneous', 'ineffective'},
        row.get('game_id', ''), row.get('observation_id', '')))
    return windows[:limit]


def _classification_visual_attachments(data, artifact_root, *, max_images=MAX_CLASSIFICATION_IMAGES):
    """Return bounded, exact screenshot attachments and their decision provenance."""
    root = Path(artifact_root).expanduser().resolve()
    windows = _classification_decision_windows(data, limit=48)
    # Exact pre/post pairs have priority for outcome judgments. Single source
    # frames follow for candidate appropriateness where no execution occurred.
    paired_windows, single_windows = [], []
    for window in windows:
        pair = window.get('action_screenshot_pair') or {}
        pre = pair.get('pre_action') if isinstance(pair.get('pre_action'), dict) else {}
        post = pair.get('post_action') if isinstance(pair.get('post_action'), dict) else {}
        (paired_windows if pre.get('path') and post.get('path') else single_windows).append(window)
    paired_windows.sort(key=lambda row: (
        not bool(row.get('behavior_selected_by_cpu')),
        row.get('classification') not in {'erroneous', 'ineffective'},
        row.get('game_id', ''), row.get('observation_id', '')))
    single_windows.sort(key=lambda row: (
        not bool(row.get('behavior_selected_by_cpu')),
        not bool(row.get('behavior_type') or row.get('candidate_ids')),
        row.get('classification') not in {'erroneous', 'ineffective'},
        row.get('game_id', ''), row.get('observation_id', '')))
    # Reserve one third of the image budget for source-state judgments without
    # an execution pair; cap complete pairs at two thirds so one long trace does
    # not crowd out CPU-selected behavior candidates.
    pair_image_budget = (max_images * 2 // 3) // 2 * 2
    prioritized_pairs = paired_windows[:pair_image_budget // 2]
    windows = prioritized_pairs + single_windows + paired_windows[len(prioritized_pairs):]
    images = []
    records = []
    attached_paths = set()

    def resolve(relative):
        if not relative:
            return None
        candidate = Path(str(relative)).expanduser()
        candidate = candidate.resolve() if candidate.is_absolute() else (root / candidate).resolve()
        if not candidate.is_file() or not candidate.is_relative_to(root):
            return None
        return candidate

    for window in windows:
        pair = window.get('action_screenshot_pair') or {}
        pre = pair.get('pre_action') if isinstance(pair.get('pre_action'), dict) else {}
        post = pair.get('post_action') if isinstance(pair.get('post_action'), dict) else {}
        pre_path, post_path = resolve(pre.get('path')), resolve(post.get('path'))
        if pre_path and post_path:
            selected = [('pre_action', pre_path), ('post_action', post_path)]
        elif pre_path:
            selected = [('pre_action', pre_path)]
        elif post_path:
            selected = [('post_action', post_path)]
        else:
            context = window.get('screenshot_context') or []
            source = resolve(window.get('screenshot_ref')) or next((
                resolve(item.get('path')) for item in context if isinstance(item, dict) and
                resolve(item.get('path'))), None)
            selected = [('source_observation', source)] if source else []
        new_paths = [path for _, path in selected if str(path) not in attached_paths]
        if not new_paths or len(images) + len(new_paths) > max_images:
            continue
        indexed = []
        for role, path in selected:
            key = str(path)
            if key in attached_paths:
                continue
            images.append(path)
            attached_paths.add(key)
            indexed.append({'index': len(images), 'role': role,
                'path': path.relative_to(root).as_posix()})
        records.append({key: window.get(key) for key in (
            'game_id', 'episode_id', 'component', 'observation_id', 'behavior_type',
            'candidate_ids', 'behavior_selected_by_cpu') if window.get(key) is not None} | {
                'event_id': next((event.get('event_id') for event in window.get('events', [])
                    if event.get('event_type') == 'cpu.action_selection'), None),
                'execution_ids': pair.get('execution_ids') or [], 'images': indexed})
        if len(images) >= max_images:
            break
    return images, records


def _compact_functional_classification(data):
    """Keep G1-G6 classification evidence useful without copying verbose timelines."""
    groups = {
        'G1': ('event_count', 'initial_objective', 'objective_status', 'initialization_event_id',
               'initialization_latency_s', 'refinement_count'),
        'G2': ('event_count', 'lifecycle_state_counts', 'lifecycle_state_seconds',
               'uncertain_lifecycle_time_fraction', 'lifecycle_gate_status', 'player_identity',
               'relevant_entities', 'entity_update_counts_by_role', 'spatial_snapshot_count',
               'spatial_update_interval_s_mean', 'spatial_source_freshness_s_max'),
        'G3': ('event_count', 'decision_count', 'reusable_behavior_pipeline',
               'visual_assessment_coverage'),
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
                     'behavior_id', 'behavior', 'behavior_type', 'action', 'target', 'source')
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
        artifact_slug = _issue_artifact_slug(issue['issue_id'])
        response = codex_call(prompt, INVESTIGATION_SCHEMA, model, reasoning,
                              output/'calls'/artifact_slug, timeout_s)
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
        file = output/'issues'/f"{artifact_slug}.json"
        if prior_result and prior_result != response:
            history_file = output/'issues'/f"{artifact_slug}.history.json"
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
    classification_issue_reserve_s = issue_timeout_s if max_issues > 0 else 0.0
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
    visual_images, visual_attachment_records = _classification_visual_attachments(stable_data, root)
    stable_data['visual_assessment_attachments'] = visual_attachment_records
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
        first_attempt_assessments = []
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
                'attached_visual_evidence': visual_attachment_records,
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
                      'Independently assess representative reusable-behavior decisions, not only decisions already labelled weak. For each supplied behavior window, distinguish candidate availability, CPU selection, final arbitration, physical dispatch and observed progress; selection alone is not execution. Prioritize CPU-selected behaviors, behavior candidates rejected at arbitration, and repeated ineffective behavior patterns. Inspect exact pre_action and post_action screenshots when present and cite the supplied decision event and observation IDs. If execution or either frame is absent, state why the behavior outcome cannot be judged and do not infer effectiveness from selection, execution success or evaluator score alone.\n'
                      'Independently judge whether tactical recommendations and CPU actions were appropriate for the actual game state. Inspect action_screenshot_pair.pre_action and post_action images first; these images are linked to the confirmed physical execution and its outcome observation. If either is absent, use the listed missing reasons and mark visual_appropriateness=unclear. Do not infer appropriateness from acceptance, execution success, score change or outcome alone. Distinguish decision quality from whether the physical action caused a later effect. Also review strategic decisions where the evidence supports it. Return up to 24 decision_assessments, balanced across games and CPU/tactical components, only where trace and retained screenshot evidence support a judgment. Include exact event and observation references, pre/post screenshot paths, confidence 0..1, causal_status, visual_appropriateness and visual_evidence_basis. Keep sampled LLM judgments separate from deterministic component totals. Return an empty array when evidence is insufficient. Never modify files or run gameplay.\n' + json.dumps({'evidence': compact_evidence,
                      'roadmap_and_functional_map_and_issue_register': classifier_docs}, ensure_ascii=False))
            stage['context_bytes'] = len(prompt.encode('utf-8'))
            try:
                classification_timeout = max(1.0, min(float(timeout_s),
                    total_budget_s - (time.monotonic() - started) -
                    CONSOLIDATION_RESERVE_S - classification_issue_reserve_s))
                if visual_images:
                    classification = codex_call(prompt, CLASSIFICATION_SCHEMA, model, reasoning,
                        output/'calls'/'classification', classification_timeout,
                        images=visual_images)
                else:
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
                    CONSOLIDATION_RESERVE_S - classification_issue_reserve_s))
                first_attempt_assessments = list((classification or {}).get('decision_assessments') or [])
                if visual_images:
                    classification = codex_call(retry_prompt, CLASSIFICATION_SCHEMA, model, reasoning,
                        output/'calls'/'classification-retry-2', classification_timeout,
                        images=visual_images)
                else:
                    classification = codex_call(retry_prompt, CLASSIFICATION_SCHEMA, model, reasoning,
                        output/'calls'/'classification-retry-2', classification_timeout)
                classification['decision_assessments'] = _merge_decision_assessments(
                    classification.get('decision_assessments'), first_attempt_assessments)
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
        artifact_slug = _issue_artifact_slug(ident)
        file = output/'issues'/f'{artifact_slug}.json'
        previous_item = manifest['investigations'].get(ident, {})
        stored_result = load(file)
        source_paths = re.findall(r'(?:harnesses|gca|env|tools)/[A-Za-z0-9_./-]+\.py', issue['source'])
        relevant_sources = {name: file_digest(ROOT/name) for name in sorted(set(source_paths))}
        context_budget_tokens = model_input_token_budget(model)
        issue_key = digest([issue, evidence_hash, model, reasoning,
                            ISSUE_EVIDENCE_CONTEXT_VERSION, context_budget_tokens,
                            relevant_sources if relevant_sources else source_hash])
        prior_matches = _prior_result_matches_issue(previous_item, issue, issue_key)
        prior_result = stored_result if prior_matches else None
        if stored_result is not None and not prior_matches:
            old_fingerprint = str(previous_item.get('fingerprint') or digest(stored_result))
            history_path = output/'issue-history'/f'{artifact_slug}-{old_fingerprint[:16]}.json'
            if not history_path.exists():
                atomic_json(history_path, stored_result)
            file.unlink(missing_ok=True)
            previous_item = {**previous_item,
                'superseded_result_path': str(history_path.relative_to(output)),
                'superseded_issue_identity': previous_item.get('issue_identity')}
        if (prior_result and prior_result.get('status') == 'incomplete' and
                previous_item.get('fingerprint') == issue_key and ident not in rerun):
            saved_response = load(output/'calls'/artifact_slug/'last_response.json')
            recovered = _validated_saved_completion(saved_response, versions, current_version)
            if recovered is not None:
                # The prior worker produced a complete structured response, but
                # an overly narrow source-reference validator left it marked
                # incomplete. Revalidate and promote it without another model
                # call, preserving its evidence and recording the recovery.
                results[ident] = recovered
                atomic_json(file, recovered)
                history = list(previous_item.get('attempt_history') or [])
                if history and history[-1].get('status') == 'incomplete':
                    history[-1] = {**history[-1], 'status': 'complete',
                        'validation_recovered': True, 'error': None}
                previous_item.update(status='complete', last_attempt_status='complete',
                    error=None, attempt_history=history, validation_recovered=True)
                manifest['investigations'][ident] = previous_item
                atomic_json(manifest_path, manifest)
                reused_ids.add(ident)
                continue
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
                'fingerprint': issue_key, 'issue_identity': _issue_identity(issue)}
            atomic_json(manifest_path, manifest)
            continue
        item = {'status': 'running', 'attempts': previous_item.get('attempts', 0)+1,
                'output': f'issues/{_issue_artifact_slug(ident)}.json', 'fingerprint': issue_key,
                'issue_identity': _issue_identity(issue),
                'attempt_history': list(previous_item.get('attempt_history') or [])}
        if not item['attempt_history'] and previous_item.get('status') in {
                'complete', 'incomplete', 'failed', 'timed_out'}:
            item['attempt_history'].append({key: previous_item.get(key) for key in
                ('status', 'duration_s', 'attempts', 'error', 'context_bytes')})
        issue_context = _issue_evidence_context(stable_data, root, issue)
        prompt_header = (
            'Investigate this one issue read-only. Use the compact evidence index below first. '
            'Resolve exactly the investigation_question; do not summarize unrelated benchmark metrics. '
            'Inspect additional evidence only by retrieving the referenced trace line, screenshot or source '
            'file from artifact_root. Never load or reproduce a full trace, bulk screenshot payload or '
            'repetitive event list. The complete deterministic evidence and JSONL traces remain authoritative. '
            'Do not modify files or run gameplay. Report trace IDs, observation IDs, screenshot paths, source '
            'functions, confirmed root cause or uncertainty, a concrete correction, regression test and '
            'measurable acceptance criteria. Retain useful partial results. Assess semantic decisions only '
            'when exact pre/post screenshot and trace evidence supports it; distinguish decision quality from '
            'causal outcome and do not infer causality from score changes. '
            f'Current benchmark version: {current_version or "unavailable"}. For a DEFECT, '
            'updated_classification.target_version may use that exact version for a current corrective patch; '
            'roadmap_milestone must be an authoritative roadmap label. Return updated_classification as a '
            'structured object with category, severity, functions, roadmap_milestone, target_version, '
            'blocks_progression and justification; use Unresolved when unsupported. A proposal never changes '
            'the persistent register.\n')

        def make_prompt(context):
            payload = {'issue': issue, 'artifact_root': str(root),
                'reference_roots': [str(p) for p in references],
                'prior_investigation': _compact_prior_investigation(prior_result),
                'register_evidence': _registered_issue_excerpt(
                    docs.get('docs/abti-issues.md', ''), ident),
                'issue_evidence': context}
            return prompt_header + json.dumps(payload, ensure_ascii=False)

        prompt = make_prompt(issue_context)
        # A first compact pass retains exact trace references and screenshots.
        # If the selected model's token budget is smaller, trim optional samples
        # before deferring; the artifact index always remains for on-demand reads.
        if estimate_prompt_tokens(prompt) > context_budget_tokens:
            issue_context['trace_events'] = issue_context.get('trace_events', [])[:6]
            issue_context['component_decision_windows'] = issue_context.get(
                'component_decision_windows', [])[:1]
            issue_context['relevant_checks'] = issue_context.get('relevant_checks', [])[:4]
            issue_context['functional_findings'] = issue_context.get(
                'functional_findings', [])[:2]
            for source_ref in issue_context.get('source_references', []):
                source_ref.pop('excerpt', None)
            for artifact_ref in issue_context.get('artifact_references', []):
                if artifact_ref.get('kind') == 'source_files':
                    artifact_ref['items'] = issue_context.get('source_references', [])
            prompt = make_prompt(issue_context)
        if estimate_prompt_tokens(prompt) > context_budget_tokens:
            issue_context['trace_events'] = issue_context.get('trace_events', [])[:3]
            issue_context['component_decision_windows'] = []
            issue_context['relevant_checks'] = issue_context.get('relevant_checks', [])[:2]
            issue_context['per_game_metrics'] = {}
            prompt = make_prompt(issue_context)
        estimated_tokens = estimate_prompt_tokens(prompt)
        item.update({'context_budget_tokens': context_budget_tokens,
            'estimated_prompt_tokens': estimated_tokens})
        if (estimated_tokens > context_budget_tokens or
                len(prompt.encode('utf-8')) > MAX_INVESTIGATION_PROMPT_BYTES):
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
        history_path = output/'issues'/f"{_issue_artifact_slug(issue['issue_id'])}.history.json"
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
