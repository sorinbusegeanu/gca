"""Dedicated configuration for the independent GCA Starter runner."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class EvaluationSettings:
    game_ids: tuple[str, ...]
    duration_s: float
    repetitions: int
    seed: int
    benchmark_version: str
    run_id: str
    output: Path
    artifact_profile: str = "lean"
    eval_start_restart: bool = False
    start_restart_opportunity_limit: int = 5
    no_postmortem: bool = False


@dataclass(frozen=True)
class StrategicModelSettings:
    backend: str
    model_id: str
    endpoint: str | None
    reasoning_effort: str | None
    max_tokens: int | None = 4096
    timeout_s: float = 120.0
    strata_prefix_cache: bool = False


@dataclass(frozen=True)
class StrategicPromptSettings:
    variant: str
    call_interval_s: float
    initial_wait_s: float
    screenshot_interval_s: float
    max_scripts: int
    max_words: int
    max_images: int = 10


@dataclass(frozen=True)
class ScriptExecutionSettings:
    explorer_seed: int = 7


@dataclass(frozen=True)
class DebugSettings:
    enabled: bool = False


@dataclass(frozen=True)
class GcaStarterConfig:
    evaluation: EvaluationSettings
    strategic_model: StrategicModelSettings | None
    strategic_prompt: StrategicPromptSettings | None
    script_execution: ScriptExecutionSettings
    debug: DebugSettings
    ppocr_enabled: bool = True

    @property
    def cpu_only(self) -> bool:
        return self.strategic_model is None
