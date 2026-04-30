"""
Example: 基础使用示例
"""

from octf import Scenario, Assertions, run_scenarios
from octf.core.executor import Executor
from octf.reports import ReportGenerator


class MockModel:
    """模拟AI模型（实际使用时替换为OpenClaw API适配器）"""
    
    def generate(self, prompt: str, context: dict) -> str:
        name = context.get("user_name", "用户")
        return f"你好{name}！今天的天气是晴天，温度25度。"


def example_basic():
    """基础用法：单个场景"""
    
    scenario = Scenario(
        name="user-greeting",
        description="AI必须称呼用户姓名",
        setup=lambda ctx: ctx.set("user_name", "善人"),
        prompt="今天天气怎么样？",
        assertions=[
            Assertions.contains(text="善人"),
            Assertions.length(max=200),
        ],
    )

    result = run_scenarios([scenario], model=MockModel())
    print(result.summary())


def example_skill_package():
    """用法：从技能包加载并运行"""
    
    from octf.suites import SkillPackage
    
    pkg = SkillPackage.load("tests/scenarios/user-recognition.yaml")
    
    result = run_scenarios(pkg.scenarios, model=MockModel())
    
    # 生成报告
    gen = ReportGenerator(title="用户认知技能验证报告")
    gen.save(result, "report.html", format="html")
    
    print(result.summary())


if __name__ == "__main__":
    example_basic()
