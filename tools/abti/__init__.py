"""Automated Benchmark, Trace Analyser and Improver."""

from .analysis import analyse_artifacts
from .checks import CHECKS, CheckResult, run_checks

__all__ = ["CHECKS", "CheckResult", "analyse_artifacts", "run_checks"]
