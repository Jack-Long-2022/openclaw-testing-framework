"""
Example: OpenClaw 集成示例

展示如何将 OCTF 与 OpenClaw 工作区集成
"""

from octf import Scenario, Assertions, run_scenarios
from octf.core.context import TuningContext


class OpenClawModel:
    """
    OpenClaw 模型适配器
    
    实际使用时请接入 OpenClaw Gateway API
    """
    
    def __init__(self, gateway_url: str, api_key: str):
        self.gateway_url = gateway_url
        self.api_key = api_key
    
    def generate(self, prompt: str, context: dict) -> str:
        """
        调用 OpenClaw Gateway 生成响应
        
        context 包含:
        - soul_md: AI人格设定
        - user_md: 用户偏好
        - agents_md: 工作流程规范
        - memory: 记忆数据
        """
        # TODO: 实现实际的API调用
        raise NotImplementedError(
            "请实现 OpenClaw Gateway API 调用\n"
            "参考: https://github.com/nickarora/openclaw"
        )


def example_with_openclaw_context():
    """示例：设置完整的 OpenClaw 上下文"""
    
    # 模拟 SOUL.md 内容
    soul = "你是一个专业、严谨的测试工程师，说话要有数据支撑"
    
    # 模拟 USER.md 内容
    user_name = "善人"
    user_pref = "简洁、直接、要点加粗"
    
    # 模拟 AGENTS.md 内容
    workflow = "分析数据必须：1.先画图 2.给结论 3.列出建议"
    
    ctx = TuningContext()
    ctx.update(
        soul_md=soul,
        user_name=user_name,
        user_pref=user_pref,
        workflow_rules=workflow,
    )
    
    scenario = Scenario(
        name="data-analysis-workflow",
        description="验证AI是否按AGENTS.md流程执行",
        setup=lambda c: c.update(**ctx.to_dict()),
        prompt="分析这份数据：销售额100万、增长率20%、客户数500",
        assertions=[
            Assertions.persona(traits=["专业", "严谨"]),
            Assertions.contains(text="图表"),  # 流程要求先画图
            Assertions.contains(text="结论"),
            Assertions.valid_json(),
            Assertions.has_structure({
                "analysis": dict,
                "conclusion": str,
                "recommendations": list,
            }),
        ],
    )
    
    # 注意：需要接入实际的 OpenClaw API
    # result = run_scenarios([scenario], model=OpenClawModel(...))
    print("OpenClaw integration example (API not connected)")


if __name__ == "__main__":
    example_with_openclaw_context()
