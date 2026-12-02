import json
from pathlib import Path

import pytest

from tools.abti import staged


def issue(ident, blocker=False):
    return dict(issue_id=ident, title='Example', category='DEFECT', severity='high', functions=['F2'],
        affected_games='game', evidence='trace event', source='harnesses/hybrid.py', root_cause='unknown',
        roadmap_milestone='V8.1', target_version='V8.1', blocks_progression=blocker,
        needs_investigation=True, investigation_priority='high', investigation_question='Why?',
        candidate_roadmap_associations=['V8.2'])


def result():
    return dict(status='complete', confirmed_evidence='event', root_cause='cause', confidence='high',
                source='source', correction='fix', test='test', acceptance='passes',
                updated_classification='', uncertainties='')


def dataset():
    return {'benchmark': {'config': {'run_id': 'example'}}, 'checks': [], 'source_revision': 'rev'}


def test_stages_resume_after_individual_timeout(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            return {'issues': [issue('V81-01'), issue('V81-05', True), issue('V81-06', True)]}
        if directory.name == 'V81-06':
            raise TimeoutError('timeout')
        return result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='model', reasoning='medium', output=tmp_path/'out', timeout_s=5, total_budget_s=60)
    first = staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['classification', 'V81-05', 'V81-06', 'V81-01']
    assert first['issue_count'] == 3 and first['investigation_counts']['failed'] == 1
    assert first['actionable_improvement_count'] == 2
    assert (tmp_path/'out/issues/V81-05.json').exists()
    calls.clear()
    second = staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['V81-06']
    assert second['issue_count'] == 3
    manifest = json.loads((tmp_path/'out/investigation-manifest.json').read_text())
    assert manifest['investigations']['V81-06']['attempts'] == 2
    assert manifest['investigations']['V81-05']['attempts'] == 1


def test_classification_validation_failure_preserves_evidence(tmp_path, monkeypatch):
    def bad(*args, **kwargs):
        raise ValueError('missing field')
    monkeypatch.setattr(staged, 'codex_call', bad)
    out = tmp_path/'out'
    result_data = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium', output=out)
    assert result_data['status'] == 'failed'
    assert json.loads((out/'evidence-package.json').read_text())['data']['checks'] == []
    assert json.loads((out/'investigation-manifest.json').read_text())['stages']['classification']['status'] == 'failed'


def test_schema_validation_rejects_invalid_values():
    value = {'issues': [issue('V81-01')]}
    staged.validate(value, staged.CLASSIFICATION_SCHEMA)
    value['issues'][0]['blocks_progression'] = 'yes'
    with pytest.raises(ValueError, match='boolean'):
        staged.validate(value, staged.CLASSIFICATION_SCHEMA)


def test_revision_and_evidence_invalidation(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        return {'issues': []}
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['classification']
    changed = dataset() | {'source_revision': 'other'}
    staged.run(changed, tmp_path, [], **opts)
    assert calls == ['classification', 'classification']


def test_duplicate_ids_merge_and_targeted_rerun(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            one = issue('V81-05', True)
            two = issue('V81-05', True)
            two['evidence'] = 'additional event'
            return {'issues': [one, two]}
        return result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    first = staged.run(dataset(), tmp_path, [], **opts)
    assert first['issue_count'] == 1
    assert 'additional event' in first['issues'][0]['evidence']
    calls.clear()
    staged.run(dataset(), tmp_path, [], rerun=('V81-05',), **opts)
    assert calls == ['V81-05']


def test_total_limit_defers_remaining_investigations(tmp_path, monkeypatch):
    monkeypatch.setattr(staged, 'codex_call', lambda prompt, schema, model, reasoning, directory, timeout:
        {'issues': [issue('V81-05', True), issue('V81-06', True)]} if directory.name == 'classification' else result())
    output = tmp_path/'out'
    review = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium', output=output, max_issues=1)
    assert review['status'] == 'limited'
    assert review['investigation_counts']['complete'] == 1
    assert review['investigation_counts']['deferred'] == 1
    assert review['issue_count'] == 2


def test_interrupted_investigation_is_retried(tmp_path, monkeypatch):
    def fake(prompt, schema, model, reasoning, directory, timeout):
        return {'issues': [issue('V81-05')]} if directory.name == 'classification' else result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    path = tmp_path/'out/investigation-manifest.json'
    manifest = json.loads(path.read_text())
    manifest['investigations']['V81-05']['status'] = 'running'
    staged.atomic_json(path, manifest)
    staged.run(dataset(), tmp_path, [], **opts)
    manifest = json.loads(path.read_text())
    assert manifest['investigations']['V81-05']['attempts'] == 2


def test_failed_rerun_keeps_previous_issue_evidence(tmp_path, monkeypatch):
    def good(prompt, schema, model, reasoning, directory, timeout):
        return {'issues': [issue('V81-05')]} if directory.name == 'classification' else result()
    monkeypatch.setattr(staged, 'codex_call', good)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    def fail(*args, **kwargs):
        raise TimeoutError('timed out')
    monkeypatch.setattr(staged, 'codex_call', fail)
    review = staged.run(dataset(), tmp_path, [], rerun=('V81-05',), **opts)
    assert review['investigation_counts']['failed'] == 1
    assert review['issues'][0]['root_cause'] == 'cause'
    assert review['issues'][0]['investigation_status'] == 'failed'
    assert review['investigation_details']['V81-05']['retained_previous_result']


def test_only_referenced_source_invalidates_issue(tmp_path, monkeypatch):
    calls = []
    original = staged.file_digest
    versions = {'harnesses/hybrid.py': 'first', 'harnesses/lifecycle.py': 'first'}
    def files(path):
        name = str(path.relative_to(staged.ROOT))
        return versions.get(name, original(path))
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            first, second = issue('V81-05'), issue('V81-06')
            second['source'] = 'harnesses/lifecycle.py'
            return {'issues': [first, second]}
        return result()
    monkeypatch.setattr(staged, 'file_digest', files)
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    calls.clear()
    versions['harnesses/lifecycle.py'] = 'changed'
    staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['V81-06']
