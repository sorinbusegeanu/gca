"""Independent switches for implemented gameplay capabilities."""
from __future__ import annotations

from dataclasses import dataclass, fields


@dataclass(frozen=True, slots=True)
class CapabilityConfig:
    entity_discovery: bool = True
    entity_tracking: bool = True
    dynamic_cpu_candidates: bool = True
    semantic_learning: bool = True
    reusable_behaviors: bool = True
    productive_persistence: bool = True
    mechanics_experiments: bool = True
    continuous_capture: bool = True
    # Strategic / slow-model requests are independent from the fast tactical
    # model and can be disabled for CPU-only capability ablations.
    slow_llm: bool = True
    tactical_vlm: bool = False
    spatial_world_model: bool = False
    autonomous_object_discovery: bool = False
    robust_spatial_correlation: bool = False
    visual_navigation_reconstruction: bool = False
    spatial_control_primitives: bool = False

    def __post_init__(self):
        if any(not isinstance(getattr(self, name), bool) for name in self.__dataclass_fields__):
            raise ValueError("capability switches must be booleans")
    @classmethod
    def from_mapping(cls, value):
        if value is None:
            return cls()
        if isinstance(value, cls):
            return value
        if not isinstance(value, dict) or set(value) - set(cls.__dataclass_fields__) - {
                # Historical profiles retain their original serialized identity,
                # but these removed capabilities are ignored at runtime.
                "controller_replay_validation", "controller_effectiveness_monitoring"}:
            raise ValueError("capabilities must contain only known boolean switches")
        if any(not isinstance(item, bool) for item in value.values()):
            raise ValueError("capability switches must be booleans")
        config = cls(**{key: item for key, item in value.items()
                        if key in cls.__dataclass_fields__})
        return config


CAPABILITY_FIELDS = tuple(field.name for field in fields(CapabilityConfig))
