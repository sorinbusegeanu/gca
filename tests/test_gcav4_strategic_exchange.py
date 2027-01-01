"""Regressions for V9 indicator discovery and strategic request scheduling."""
from agents._gcav4.prompt_v9 import validate


def test_new_indicator_can_be_measured_in_its_discovery_response():
    accepted = validate({"objective_indicators": [
        {"name": "health", "direction": "maintain"},
        {"name": "invalid", "direction": "random"}],
        "measurements": {"score": 120, "health": 80, "invalid": 1}})
    assert accepted["measurements"] == {"score": 120, "health": 80}
    assert accepted["objective_indicators"] == [{"name": "health", "kind": "resource",
        "reward_semantics": {"direction": "maintain"}}]
