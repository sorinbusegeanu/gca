import pytest

from agents._gcastarter.episode_memory import (
    CATEGORY_WORD_BUDGETS,
    apply_memory_updates,
    expire_spatial_memory,
    legacy_findings_updates,
)


def test_memory_updates_support_add_update_remove_and_merge_atomically():
    current = [
        {"id": "move", "category": "TECHNIQUES", "content": "Use a short jump to cross gaps."},
        {"id": "stuck", "category": "FAILURES", "content": "Holding right against a wall makes no progress."},
    ]
    updated = apply_memory_updates(current, [
        {"op": "UPDATE", "entry_id": "move", "content": "Use a short jump to cross reachable gaps."},
        {"op": "MERGE", "entry_ids": ["move", "stuck"], "id": "movement", "category": "TECHNIQUES",
         "content": "Use a short jump for reachable gaps; holding right at a wall fails."},
        {"op": "ADD", "id": "score", "category": "MECHANICS", "content": "Score increases when a target is cleared."},
        {"op": "REMOVE", "entry_id": "score"},
    ])
    assert updated == [{"id": "movement", "category": "TECHNIQUES",
                        "content": "Use a short jump for reachable gaps; holding right at a wall fails."}]
    assert current[0]["id"] == "move"


def test_invalid_memory_update_batch_preserves_original_memory():
    current = [{"id": "verified", "category": "MECHANICS", "content": "Space starts a round."}]
    with pytest.raises(ValueError):
        apply_memory_updates(current, [
            {"op": "ADD", "id": "new", "category": "TECHNIQUES", "content": "Short bursts work."},
            {"op": "REMOVE", "entry_id": "missing"},
        ])
    assert current == [{"id": "verified", "category": "MECHANICS", "content": "Space starts a round."}]


def test_category_budgets_and_spatial_expiration_are_enforced():
    assert CATEGORY_WORD_BUDGETS == {
        "MECHANICS": 60, "TECHNIQUES": 100, "FAILURES": 60, "SPATIAL": 30}
    current = [{"id": "spot", "category": "SPATIAL", "content": "Player at left door."},
               {"id": "jump", "category": "TECHNIQUES", "content": "Jump across short gaps."}]
    with pytest.raises(ValueError, match="TECHNIQUES"):
        apply_memory_updates(current, [{"op": "ADD", "id": "large", "category": "TECHNIQUES",
                                        "content": "word " * 100}])
    assert expire_spatial_memory(current) == current[1:]
    replaced = apply_memory_updates(current, [{"op": "ADD", "id": "new-spot",
        "category": "SPATIAL", "content": "Player reached the upper platform."}])
    assert [entry["id"] for entry in replaced if entry["category"] == "SPATIAL"] == ["new-spot"]


def test_v6_spatial_findings_remain_one_complete_structured_entry_per_target():
    findings = ("SPATIAL: target=blue door; coordinates=(0.25,0.75); "
        "persistence=persistent; evidence=blue door label visible\n"
        "SPATIAL: target=enemy 2; coordinates=(0.8,0.4); "
        "persistence=moving; evidence=red sprite beside player")
    updates = legacy_findings_updates([], findings)
    spatial = [item for item in updates if item["category"] == "SPATIAL"]
    assert len(spatial) == 2
    assert spatial[0]["id"] != spatial[1]["id"]
    assert "target=blue door; coordinates=(0.25,0.75); persistence=persistent; " \
        "evidence=blue door label visible" in spatial[0]["content"]
    assert "target=enemy 2; coordinates=(0.8,0.4); persistence=moving; " \
        "evidence=red sprite beside player" in spatial[1]["content"]

    updated = legacy_findings_updates([{
        "id": spatial[0]["id"], "category": "SPATIAL",
        "content": spatial[0]["content"]}], findings.replace("0.25,0.75", "0.3,0.7"))
    changed = next(item for item in updated if item.get("entry_id") == spatial[0]["id"])
    assert "coordinates=(0.3,0.7)" in changed["content"]
    assert "coordinates=(0.25,0.75)" not in changed["content"]
    retained = apply_memory_updates([{
        "id": spatial[0]["id"], "category": "SPATIAL",
        "content": spatial[0]["content"]}], updated)
    from agents._gcastarter.episode_memory import format_episode_memory
    rendered = format_episode_memory(retained)
    assert '"SPATIAL: target=blue door; coordinates=(0.3,0.7); persistence=persistent; ' \
        'evidence=blue door label visible"' in rendered
    assert len([entry for entry in retained if entry["category"] == "SPATIAL"]) == 2


def test_v6_spatial_continuations_stay_inside_complete_records_and_budget():
    findings = ("SPATIAL: target=door; coordinates=(0.2,0.3); "
        "persistence=persistent; evidence=blue door visible\n"
        "near the upper platform\n"
        "SPATIAL: target=enemy; coordinates=(0.8,0.7); "
        "persistence=moving; evidence=red enemy visible")
    updates = legacy_findings_updates([], findings, max_words=12)
    spatial = [item for item in updates if item["category"] == "SPATIAL"]
    assert len(spatial) == 1
    assert spatial[0]["content"].startswith("SPATIAL: target=door;")
    assert "near the upper platform" in spatial[0]["content"]
    assert not any(item["id"] == "legacy-spatial" for item in updates)


def test_v6_spatial_memory_budget_drops_complete_records_without_cutting_them():
    from agents._gcastarter.episode_memory import apply_memory_updates_compacted

    records = [
        {"op": "ADD", "id": "v6-spatial-target-a", "category": "SPATIAL",
         "content": "SPATIAL: target=a; coordinates=(0.1,0.2); persistence=persistent; evidence=visible blue door"},
        {"op": "ADD", "id": "v6-spatial-target-b", "category": "SPATIAL",
         "content": "SPATIAL: target=b; coordinates=(0.8,0.7); persistence=moving; evidence=visible red enemy"},
    ]
    memory, _ = apply_memory_updates_compacted([], records)
    for record in memory:
        assert record["content"].startswith("SPATIAL: target=")
        assert "; coordinates=(" in record["content"]
        assert "; persistence=" in record["content"]
        assert "; evidence=" in record["content"]


def test_new_spatial_record_replaces_older_record_for_same_entity_identity():
    from agents._gcastarter.episode_memory import apply_memory_updates

    memory = [{"id": "v6-spatial-player-old", "category": "SPATIAL",
        "content": "SPATIAL: target=player; coordinates=(0.2,0.3); "
            "persistence=moving; evidence=yellow player"}]
    updates = [{"op": "ADD", "id": "v6-spatial-player-new", "category": "SPATIAL",
        "content": "SPATIAL: target=PLAYER; coordinates=(0.7,0.8); "
            "persistence=moving; evidence=yellow player at stairs"}]

    final = apply_memory_updates(memory, updates)

    assert len(final) == 1
    assert final[0]["id"] == "v6-spatial-player-new"
    assert "coordinates=(0.7,0.8)" in final[0]["content"]


def test_unlabelled_or_empty_legacy_findings_preserve_existing_findings():
    from agents._gcastarter.episode_memory import legacy_findings_updates, apply_memory_updates

    memory = [
        {"id": "legacy-mechanics", "category": "MECHANICS", "content": "doors open with a key"},
        {"id": "legacy-techniques", "category": "TECHNIQUES", "content": "the upper route worked"},
        {"id": "legacy-failures", "category": "FAILURES", "content": "the lower route was blocked"},
    ]

    for findings in ("", "MECHANICS:", "Unknown: ignored text"):
        updates = legacy_findings_updates(memory, findings)
        assert not any(update["op"] == "REMOVE" for update in updates)
        assert apply_memory_updates(memory, updates) == memory


def test_unprefixed_legacy_finding_replaces_mechanics_only():
    from agents._gcastarter.episode_memory import legacy_findings_updates, apply_memory_updates

    memory = [
        {"id": "legacy-mechanics", "category": "MECHANICS", "content": "old rule"},
        {"id": "legacy-techniques", "category": "TECHNIQUES", "content": "known route"},
    ]
    updates = legacy_findings_updates(memory, "A new rule was confirmed.")
    result = apply_memory_updates(memory, updates)

    assert {row["category"]: row["content"] for row in result} == {
        "MECHANICS": "A new rule was confirmed.", "TECHNIQUES": "known route"}


def test_spatial_compaction_keeps_latest_player_and_objective_target_before_old_objects():
    from agents._gcastarter.episode_memory import apply_memory_updates_compacted

    memory = [
        {"id": "v6-spatial-enemy", "category": "SPATIAL", "content":
            "SPATIAL: target=enemy; coordinates=(0.1,0.1); persistence=moving; evidence=red enemy"},
        {"id": "v6-spatial-crate", "category": "SPATIAL", "content":
            "SPATIAL: target=crate; coordinates=(0.2,0.2); persistence=persistent; evidence=wood crate"},
        {"id": "v6-spatial-player", "category": "SPATIAL", "content":
            "SPATIAL: target=player; coordinates=(0.3,0.3); persistence=moving; evidence=yellow player"},
        {"id": "v6-spatial-stairs", "category": "SPATIAL", "content":
            "SPATIAL: target=stairs; coordinates=(0.8,0.8); persistence=persistent; evidence=blue stairs"},
        {"id": "route-rule", "category": "MECHANICS", "content":
            "The stairs advance the floor."},
    ]
    updates = [{"op": "UPDATE", "entry_id": "v6-spatial-player", "content":
        "SPATIAL: target=player; coordinates=(0.6,0.7); persistence=moving; evidence=yellow player"}]

    compacted, details = apply_memory_updates_compacted(memory, updates,
        max_words=20, strategic_objective="Reach the stairs")

    by_id = {entry["id"]: entry["content"] for entry in compacted}
    assert "coordinates=(0.6,0.7)" in by_id["v6-spatial-player"]
    assert "v6-spatial-stairs" in by_id and "route-rule" in by_id
    assert "v6-spatial-enemy" not in by_id and "v6-spatial-crate" not in by_id
    assert set(details["omitted_entry_ids"]) == {"v6-spatial-enemy", "v6-spatial-crate"}


def test_accumulated_memory_limit_keeps_or_drops_structured_spatial_records_whole():
    from agents._gcastarter.episode_memory import apply_memory_updates_compacted

    spatial = "target=gate; coordinates=(0.2,0.3); persistence=persistent; evidence=blue gate visible"
    memory, report = apply_memory_updates_compacted([], [
        {"op": "ADD", "id": "learned", "category": "MECHANICS",
         "content": "A switch opens gate"},
        {"op": "ADD", "id": "spatial", "category": "SPATIAL", "content": spatial},
    ], max_words=7)
    assert sum(len(item["content"].split()) for item in memory) <= 7
    assert {item["id"] for item in memory} == {"learned"}
    assert "spatial" in report["omitted_entry_ids"]
    assert "learned" not in report["omitted_entry_ids"]


def test_response_contract_exposes_incremental_memory_operations_and_50_word_plan():
    from agents._gcastarter.strategic_scripts import (
        ScriptLibrary, retain_gameplay_plan, strategic_response_schema,
        validate_response)
    schema = strategic_response_schema()
    assert "memory_updates" in schema["properties"]
    v5_schema = strategic_response_schema(require_episode_memory=True,
                                         require_gameplay_plan=True)
    assert {"memory_updates", "gameplay_plan"} <= set(v5_schema["required"])
    assert len(v5_schema["properties"]["memory_updates"]["items"]["oneOf"]) == 4
    library = ScriptLibrary(allowed_keys=set(), allow_mouse=False)
    valid_plan = "word " * 50
    validated = validate_response({"recommended_script_ids": [], "new_scripts": [],
        "findings": "", "gameplay_plan": valid_plan}, library)
    assert len(validated.gameplay_plan.split()) == 50
    existing = "OBJECTIVE: reach the gate\nPLAN: 1. Move 2. Jump\nPROGRESS: Move complete; next Jump"
    assert retain_gameplay_plan(existing, "") == existing
    assert retain_gameplay_plan(existing, "OBJECTIVE: score\nPLAN: 1. Clear target\nPROGRESS: next Clear target").startswith(
        "OBJECTIVE: score")
    with pytest.raises(ValueError, match="50 words"):
        validate_response({"recommended_script_ids": [], "new_scripts": [], "findings": "",
                           "gameplay_plan": "word " * 51}, library)


def test_episode_memory_retains_updates_and_resets_at_episode_boundary():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin

    policy = object.__new__(GcaStarterGameplayMixin)
    policy._strategic_initial_wait_s = 10.0
    policy._reset_episode_state()
    policy._episode_memory = apply_memory_updates([], [{
        "op": "ADD", "id": "rule", "category": "MECHANICS",
        "content": "Space begins a round."}])
    policy._episode_memory = apply_memory_updates(policy._episode_memory, [{
        "op": "ADD", "id": "tech", "category": "TECHNIQUES",
        "content": "Short bursts avoid overshooting."}])
    assert {entry["id"] for entry in policy._episode_memory} == {"rule", "tech"}

    policy._reset_episode_state()
    assert policy._episode_memory == []


def test_scene_change_expires_spatial_memory_but_keeps_durable_knowledge():
    from collections import deque
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin

    policy = object.__new__(GcaStarterGameplayMixin)
    policy._strategic_screenshots = deque()
    policy._strategic_history = deque()
    policy._episode_memory = [
        {"id": "rule", "category": "MECHANICS", "content": "Space starts play."},
        {"id": "player", "category": "SPATIAL", "content": "Player is beside the gate."},
    ]
    policy._invalidate_stale_gameplay_recommendations()
    assert policy._episode_memory == [
        {"id": "rule", "category": "MECHANICS", "content": "Space starts play."}]

