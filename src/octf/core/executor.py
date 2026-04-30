"""
Executor: 场景执行器，对应测试框架的 Test Runner
"""

from dataclasses import dataclass
from typing import Protocol

from octf.core.scenario import Scenario, TuningContext


class AIModel(Protocol):
    """AI模型接口协议"""
    def generate(self, prompt: str, context: dict) -> str: ...
    def latency(self, prompt: str, context: dict) -> float: ...


@dataclass
class ScenarioResult:
    """场景执行结果"""
    scenario: Scenario
    passed: bool
    output: str = ""
    latency_seconds: float = 0.0
    errors: list[str] = field(default_factory=list)
    assertion_results: list["AssertionResult"] = field(default_factory=list)

    def summary(self) -> str:
        status = "✅ PASS" if self.passed else "❌ FAIL"
        return f"{status} | {self.scenario.name} | {self.latency_seconds:.2f}s"


@dataclass 
class AssertionResult:
    """断言结果"""
    assertion_name: str
    passed: bool
    message: str = ""


@dataclass
class SuiteResult:
    """套件执行结果"""
    suite_name: str
    results: list[ScenarioResult]
    total_time: float = 0.0

    def summary(self) -> str:
        passed = sum(1 for r in self.results if r.passed)
        total = len(self.results)
        return f"Suite: {self.suite_name} | {passed}/{total} passed | {self.total_time:.2f}s"


class Executor:
    """
    场景执行器（对应 Test Runner）
    负责任务：运行场景、收集断言结果、计时
    """
    
    def __init__(self, model: AIModel):
        self.model = model

    def execute(self, scenario: Scenario) -> ScenarioResult:
        """执行单个场景"""
        ctx = TuningContext()
        errors = []

        # 1. Setup
        if scenario.setup:
            scenario.setup(ctx)

        # 2. Generate
        try:
            import time
            start = time.monotonic()
            output = self.model.generate(scenario.prompt, ctx._store)
            latency = time.monotonic() - start
        except Exception as e:
            output = ""
            latency = 0.0
            errors.append(str(e))
            return ScenarioResult(scenario=scenario, passed=False, errors=errors)

        # 3. Assertions
        assertion_results = []
        for assertion in scenario.assertions:
            result = assertion.check(output, ctx._store)
            assertion_results.append(result)

        # 4. Teardown
        if scenario.teardown:
            scenario.teardown(ctx)

        passed = all(r.passed for r in assertion_results) and not errors
        return ScenarioResult(
            scenario=scenario,
            passed=passed,
            output=output,
            latency_seconds=latency,
            errors=errors,
            assertion_results=assertion_results,
        )


def run_scenarios(scenarios: list[Scenario], model: AIModel | None = None) -> SuiteResult:
    """运行多个场景（便捷入口）"""
    if model is None:
        model = DefaultOpenClawModel()
    executor = Executor(model)
    results = [executor.execute(s) for s in scenarios]
    return SuiteResult(suite_name="ad-hoc", results=results)


def run_suite(suite_name: str, model: AIModel | None = None) -> SuiteResult:
    """从技能包加载并运行场景"""
    from octf.suites import SkillPackage
    pkg = SkillPackage.load(suite_name)
    return run_scenarios(pkg.scenarios, model)


class DefaultOpenClawModel:
    """默认OpenClaw模型适配器（骨架占位）"""
    def generate(self, prompt: str, context: dict) -> str:
        raise NotImplementedError("请接入实际的OpenClaw API")
    def latency(self, prompt: str, context: dict) -> float:
        raise NotImplementedError("请接入实际的OpenClaw API")
