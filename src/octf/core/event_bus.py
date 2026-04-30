"""
EventBus: 事件总线，对应测试框架的事件/钩子机制
"""

from typing import Callable, Any
from dataclasses import dataclass, field


@dataclass
class Event:
    """事件对象"""
    name: str
    data: dict = field(default_factory=dict)


class EventBus:
    """
    事件总线（对应 pytest hooks / unittest result hooks）
    
    支持的事件：
    - scenario:before_setup
    - scenario:after_setup
    - scenario:before_generate
    - scenario:after_generate
    - scenario:before_assertions
    - scenario:after_assertions
    - scenario:before_teardown
    - scenario:after_teardown
    - suite:start
    - suite:finish
    - heartbeat:tick
    - heartbeat:alert
    """
    
    def __init__(self):
        self._handlers: dict[str, list[Callable[[Event], None]]] = {}

    def on(self, event_name: str, handler: Callable[[Event], None]) -> None:
        """注册事件处理器"""
        if event_name not in self._handlers:
            self._handlers[event_name] = []
        self._handlers[event_name].append(handler)

    def emit(self, event: Event) -> None:
        """触发事件"""
        for handler in self._handlers.get(event.name, []):
            handler(event)

    def emit_async(self, event: Event) -> None:
        """异步触发事件（用于心跳等高频率场景）"""
        import asyncio
        for handler in self._handlers.get(event.name, []):
            asyncio.create_task(self._safe_handler(handler, event))

    async def _safe_handler(self, handler: Callable, event: Event) -> None:
        try:
            if asyncio.iscoroutinefunction(handler):
                await handler(event)
            else:
                handler(event)
        except Exception:
            pass


# 全局事件总线实例
_global_bus = EventBus()

def get_event_bus() -> EventBus:
    return _global_bus
