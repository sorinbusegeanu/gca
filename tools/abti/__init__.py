"""Automated Benchmark, Trace Analyser and Improver."""

from .analysis import analyse_artifacts
from .checks import CHECKS, Check, run_checks

__all__ = ["CHECKS", "Check", "analyse_artifacts", "run_checks"]
