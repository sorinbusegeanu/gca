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
from pathlib import Path

from tools.codex_session import CodexSession

ROOT = Path(__file__).resolve().parents[2]
CATEGORIES = {'DEFECT', 'CAPABILITY_GAP', 'ROADMAP', 'OPTIMIZATION', 'INVESTIGATION'}
SEVERITIES = {'critical', 'high', 'medium', 'low'}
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
    'blocks_progression': {'type': 'boolean'}, 'needs_investigation': {'type': 'boolean'},
}, 'required': list(ISSUE_FIELDS)}
CLASSIFICATION_SCHEMA = {'type': 'object', 'additionalProperties': False,
    'properties': {'issues': {'type': 'array', 'items': ISSUE_SCHEMA}}, 'required': ['issues']}
INVESTIGATION_FIELDS = ('status', 'confirmed_evidence', 'root_cause', 'confidence', 'source',
                        'correction', 'test', 'acceptance', 'updated_classification', 'uncertainties')
INVESTIGATION_SCHEMA = {'type': 'object', 'additionalProperties': False,
    'properties': {**{name: _string() for name in INVESTIGATION_FIELDS},
                   'status': {'type': 'string', 'enum': ['complete', 'incomplete']}},
    'required': list(INVESTIGATION_FIELDS)}


def validate(value, schema, path='$'):
    kind = schema['type']
    valid = (isinstance(value, dict) if kind == 'object' else
             isinstance(value, list) if kind == 'array' else
             isinstance(value, str) if kind == 'string' else type(value) is bool)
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
        for index, item in enumerate(value):
            validate(item, schema['items'], f'{path}[{index}]')


def _child(queue, prompt, schema, model, reasoning, directory, timeout):
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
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
        worker.terminate()
        worker.join(5)
        raise TimeoutError(f'investigation exceeded {timeout:.1f}s wall-clock budget')
    finally:
        worker.join(5)
    if state != 'ok':
        raise RuntimeError(result)
    validate(result, schema)
    return result


def run(data, root, references, *, model, reasoning, output, timeout_s=180,
        total_budget_s=900, max_issues=4, refresh=False, rerun=()):
    output.mkdir(parents=True, exist_ok=True)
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
    compatible = previous.get('fingerprint') == key and previous.get('schema_version') == 1
    manifest = previous if compatible and not refresh else {
        'schema_version': 1, 'run_id': data['benchmark']['config'].get('run_id') or root.name,
        'benchmark_source_revision': data.get('source_revision'), 'analysis_git_revision': git_revision,
        'analysis_revision': analysis_revision, 'roadmap_register_revisions': revisions,
        'source_fingerprint': source_hash, 'evidence_fingerprint': evidence_hash, 'fingerprint': key,
        'stages': {}, 'investigations': {}}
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
    classification = (load(classification_path) if compatible and not refresh and
        manifest['stages'].get('classification', {}).get('status') == 'complete' else None)
    if classification:
        try:
            validate(classification, CLASSIFICATION_SCHEMA)
        except ValueError:
            classification = None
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
                'checks': [{k: row.get(k) for k in ('check_id', 'status', 'severity', 'description',
                           'explanation', 'evidence')} for row in stable_data.get('checks', [])],
                'references': stable_data.get('references'),
                'per_game': {game: {k: row.get(k) for k in ('episode_id', 'benchmark_metrics',
                    'lifecycle_state_percent', 'lifecycle_transitions', 'active_gameplay_s',
                    'recovery', 'recognized_signatures', 'action_rejections')}
                    for game, row in stable_data.get('per_game', {}).items()},
                'regressions': regression_summary, 'missing_evidence': [row.get('check_id') for row in missing_evidence],
                'evidence_package_path': str(output/'evidence-package.json'),
            }
            prompt = ('Classify benchmark findings using the evidence and roadmap. Reuse issue IDs in the register; '
                      'consolidate duplicate causes, distinguish candidate roadmap associations from established dependencies. '
                      'Use only supplied evidence. Return all relevant unresolved and previously observed issues. '
                      'No tools or further artifact browsing are needed.\n' + json.dumps({'evidence': compact_evidence,
                      'roadmap': docs}, ensure_ascii=False))
            classification = codex_call(prompt, CLASSIFICATION_SCHEMA, model, reasoning,
                                        output/'calls'/'classification', min(timeout_s, total_budget_s))
            validate(classification, CLASSIFICATION_SCHEMA)
            unique = {}
            for issue in classification['issues']:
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
            classification['issues'] = list(unique.values())
            atomic_json(classification_path, classification)
            stage['status'] = 'complete'
        except Exception as exc:
            stage.update(status='failed', error=f'{type(exc).__name__}: {exc}')
            classification = {'issues': []}
        stage['duration_s'] = round(time.monotonic()-begin, 3)
        atomic_json(manifest_path, manifest)
    issues = classification['issues']
    priority = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
    ranked = sorted((i for i in issues if i['needs_investigation']),
                    key=lambda i: (i['issue_id'] not in rerun, not i['blocks_progression'], priority.get(i['severity'], 4),
                                   priority.get(i['investigation_priority'].lower(), 4), i['issue_id']))
    results = {}
    for index, issue in enumerate(ranked):
        ident = issue['issue_id']
        file = output/'issues'/f'{ident}.json'
        previous_item = manifest['investigations'].get(ident, {})
        source_paths = re.findall(r'(?:harnesses|gca|env|tools)/[A-Za-z0-9_./-]+\.py', issue['source'])
        relevant_sources = {name: file_digest(ROOT/name) for name in sorted(set(source_paths))}
        issue_key = digest([issue, evidence_hash, analysis_revision, model, reasoning,
                            relevant_sources if relevant_sources else source_hash])
        cached = load(file) if compatible and previous_item.get('fingerprint') == issue_key else None
        if cached and previous_item.get('status') == 'complete' and ident not in rerun:
            try:
                validate(cached, INVESTIGATION_SCHEMA)
                results[ident] = cached
                continue
            except ValueError:
                pass
        remaining = total_budget_s - (time.monotonic()-started)
        if index >= max_issues or remaining <= 0:
            manifest['investigations'][ident] = {**previous_item, 'status': 'deferred'}
            atomic_json(manifest_path, manifest)
            continue
        item = {'status': 'running', 'attempts': previous_item.get('attempts', 0)+1,
                'output': f'issues/{ident}.json', 'fingerprint': issue_key}
        manifest['investigations'][ident] = item
        atomic_json(manifest_path, manifest)
        begin = time.monotonic()
        try:
            prompt = ('Investigate this one issue read-only. Inspect only directly relevant trace intervals, '
                      'screenshots and implementation. Do not modify files or run gameplay. Report evidence, '
                      'root cause confidence, concrete correction and measurable acceptance. '
                      'Mark incomplete when evidence is insufficient.\n' + json.dumps({'issue': issue,
                      'artifact_root': str(root), 'reference_roots': [str(p) for p in references],
                      'register': docs.get('docs/abti-issues.md', '')}, ensure_ascii=False))
            response = codex_call(prompt, INVESTIGATION_SCHEMA, model, reasoning,
                                  output/'calls'/ident, min(timeout_s, remaining))
            validate(response, INVESTIGATION_SCHEMA)
            if response['status'] == 'complete':
                for field in ('confirmed_evidence', 'root_cause', 'confidence', 'source',
                              'correction', 'test', 'acceptance'):
                    if not response[field].strip():
                        raise ValueError(f'{ident}: completed investigation has empty {field}')
            atomic_json(file, response)
            results[ident] = response
            item['status'] = response['status']
        except Exception as exc:
            item.update(status='failed', error=f'{type(exc).__name__}: {exc}')
            if cached:
                try:
                    validate(cached, INVESTIGATION_SCHEMA)
                    results[ident] = cached
                    item['retained_previous_result'] = True
                except ValueError:
                    pass
        item['duration_s'] = round(time.monotonic()-begin, 3)
        atomic_json(manifest_path, manifest)
    all_issues = []
    for issue in issues:
        issue = dict(issue)
        result = results.get(issue['issue_id'])
        if result:
            for key in ('confirmed_evidence', 'root_cause', 'confidence', 'source', 'correction', 'test',
                        'acceptance', 'updated_classification', 'uncertainties'):
                if result.get(key):
                    issue[key] = result[key]
        issue['investigation_status'] = manifest['investigations'].get(issue['issue_id'], {}).get('status',
            'not_required' if not issue['needs_investigation'] else 'deferred')
        all_issues.append(issue)
    relevant_ids = {issue['issue_id'] for issue in ranked}
    statuses = [item['status'] for ident, item in manifest['investigations'].items() if ident in relevant_ids]
    status = ('failed' if manifest['stages'].get('classification', {}).get('status') == 'failed' else
              'limited' if any(s != 'complete' for s in statuses) else 'complete')
    result = {'status': status, 'current_version': data['benchmark']['config'].get('benchmark_version'),
        'issues': all_issues, 'issue_count': len(all_issues),
        'actionable_improvement_count': sum(all(i.get(k) for k in ('correction', 'test', 'acceptance')) for i in all_issues),
        'investigation_counts': {s: statuses.count(s) for s in ('complete', 'incomplete', 'failed', 'deferred')},
        'investigation_details': {ident: item for ident, item in manifest['investigations'].items() if ident in relevant_ids},
        'trace_analysis': 'See classified issues and individual investigation records.',
        'evidence_limitations': [], 'failure_reason': manifest['stages'].get('classification', {}).get('error'),
        'duration_s': round(time.monotonic()-started, 3)}
    manifest['stages']['investigations'] = {'status': status, 'count': len(statuses)}
    manifest['stages']['consolidation'] = {'status': 'complete', 'output': 'consolidated.json'}
    atomic_json(output/'consolidated.json', result)
    atomic_json(manifest_path, manifest)
    return result
