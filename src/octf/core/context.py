"""
TuningContext: 调教上下文，对应 Test Context / Fixture
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class TuningContext:
    """
    调教上下文（对应 Test Context）
    
    管理SOUL.md/USER.md/AGENTS.md等配置文件的状态
    提供类似pytest fixture的setup/teardown生命周期
    
    Example:
        ctx = TuningContext()
        ctx.set("user_name", "善人")
        ctx.set("soul_md", "你是一个幽默风趣的AI助手")
        ctx.set("agents_md", "每次回复必须包含emoji")
        
        print(ctx.get("user_name"))  # "善人"
    """
    _store: dict[str, Any] = field(default_factory=dict)
    _history: list[dict[str, Any]] = field(default_factory=list)

    def set(self, key: str, value: Any) -> None:
        """设置上下文变量"""
        self._store[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """获取上下文变量"""
        return self._store.get(key, default)

    def update(self, **kwargs) -> None:
        """批量更新上下文"""
        self._store.update(kwargs)

    def push(self) -> None:
        """保存当前状态快照（用于嵌套上下文）"""
        self._history.append(self._store.copy())

    def pop(self) -> None:
        """恢复上一个状态快照"""
        if self._history:
            self._store = self._history.pop()

    def clear(self) -> None:
        """清空上下文"""
        self._store.clear()
        self._history.clear()

    def to_dict(self) -> dict[str, Any]:
        """导出为字典（用于API调用）"""
        return self._store.copy()
