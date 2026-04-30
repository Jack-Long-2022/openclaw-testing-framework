"""
Scenario: 调教场景，对应测试框架的 Test Case
"""

from dataclasses import dataclass, field
from typing import Callable, Any


@dataclass
class TuningContext:
    """
    调教上下文，对应测试框架的 Test Context / Fixture
    负责管理SOUL.md/USER.md/AGENTS.md等配置状态
    """
    _store: dict = field(default_factory=dict)

    def set(self, key: str, value: Any) -> None:
        self._store[key] = value

    def get(self, key: str, default=None) -> Any:
        return self._store.get(key, default)

    def clear(self) -> None:
        self._store.clear()


@dataclass
class Scenario:
    """
    调教场景（对应 Test Case）
    
    Attributes:
        name: 场景名称
        description: 场景描述
        setup: 前置设置函数，接收 TuningContext
        prompt: 输入给AI的提示词
        assertions: 断言列表，验证AI输出质量
        teardown: 后置清理函数
        tags: 场景标签，用于分类筛选
    """
    name: str
    description: str
    setup: Callable[[TuningContext], None] | None = None
    prompt: str = ""
    assertions: list = field(default_factory=list)
    teardown: Callable[[TuningContext], None] | None = None
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.name:
            raise ValueError("Scenario name is required")
