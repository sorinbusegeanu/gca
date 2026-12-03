"""Independent opt-in switches for experimental gameplay capabilities."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CapabilityConfig:
    entity_discovery: bool = False
    entity_tracking: bool = False
    dynamic_cpu_candidates: bool = False
    semantic_learning: bool = False
    reusable_behaviors: bool = False
    productive_persistence: bool = False
    mechanics_experiments: bool = False
    continuous_capture: bool = False

    @classmethod
    def from_mapping(cls, value):
        if value is None:
            return cls()
        if isinstance(value, cls):
            return value
        if not isinstance(value, dict) or set(value) - set(cls.__dataclass_fields__):
            raise ValueError("capabilities must contain only known boolean switches")
        if any(not isinstance(item, bool) for item in value.values()):
            raise ValueError("capability switches must be booleans")
        return cls(**value)
