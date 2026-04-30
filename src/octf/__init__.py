"""
OpenClaw Testing Framework (OCTF)
用测试工程的思维做AI调教

概念映射：
  Test Case  → Tuning Scenario
  Test Suite → Skill Package
  Assertion  → Output Validator
  CI/CD      → Heartbeat Engine
  Report     → Tuning Report
"""

__version__ = "0.1.0"

from octf.core.scenario import Scenario
from octf.core.executor import run_scenarios, run_suite
from octf.assertions import Assertions
from octf.suites import SkillPackage

__all__ = [
    "Scenario",
    "run_scenarios",
    "run_suite",
    "Assertions",
    "SkillPackage",
]
