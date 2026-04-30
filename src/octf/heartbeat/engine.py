"""
HeartbeatEngine: 心跳引擎（对应 CI/CD Pipeline）

定期运行场景验证，监控AI调教效果是否衰退
"""

import time
import threading
from dataclasses import dataclass
from typing import Callable, Awaitable

from octf.core.executor import Executor, ScenarioResult
from octf.core.scenario import Scenario


@dataclass
class HeartbeatAlert:
    """心跳告警"""
    scenario_name: str
    message: str
    severity: str = "warning"  # "info" | "warning" | "critical"
    timestamp: float = 0.0


class HeartbeatMonitor:
    """
    心跳监控器（对应 CI/CD 的持续集成任务）
    
    功能：
    - 定期执行场景验证
    - 检测调教效果衰退
    - 触发告警
    
    Example:
        monitor = HeartbeatMonitor(
            scenarios=[...],
            interval_seconds=30,
            on_alert=lambda alert: send_notification(alert),
        )
        monitor.start()
    """
    
    def __init__(
        self,
        scenarios: list[Scenario],
        interval_seconds: float = 60.0,
        on_alert: Callable[[HeartbeatAlert], None] | None = None,
        executor: Executor | None = None,
    ):
        self.scenarios = scenarios
        self.interval_seconds = interval_seconds
        self.on_alert = on_alert
        self.executor = executor
        self._running = False
        self._thread: threading.Thread | None = None
        self._history: list[ScenarioResult] = []

    def start(self) -> None:
        """启动心跳监控（后台线程）"""
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        """停止心跳监控"""
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)

    def _run(self) -> None:
        """心跳主循环"""
        while self._running:
            self.tick()
            time.sleep(self.interval_seconds)

    def tick(self) -> list[ScenarioResult]:
        """
        执行一次心跳检查
        对应CI/CD的一次pipeline触发
        """
        if not self.executor:
            from octf.core.executor import Executor
            self.executor = Executor(DefaultModel())
        
        results = []
        for scenario in self.scenarios:
            result = self.executor.execute(scenario)
            results.append(result)
            self._history.append(result)
            
            if not result.passed:
                alert = HeartbeatAlert(
                    scenario_name=scenario.name,
                    message=f"Scenario '{scenario.name}' failed",
                    severity="critical" if result.errors else "warning",
                    timestamp=time.time(),
                )
                if self.on_alert:
                    self.on_alert(alert)
        
        return results

    def get_history(self) -> list[ScenarioResult]:
        """获取心跳历史"""
        return self._history.copy()

    def health_check(self) -> dict:
        """
        健康检查（类比 /health 端点）
        返回当前心跳监控的健康状态
        """
        if not self._history:
            return {"status": "no_data", "message": "No heartbeat data yet"}
        
        recent = self._history[-10:]
        passed = sum(1 for r in recent if r.passed)
        return {
            "status": "healthy" if passed == len(recent) else "degraded",
            "recent_pass_rate": f"{100*passed/len(recent):.1f}%",
            "total_runs": len(self._history),
            "interval_seconds": self.interval_seconds,
        }


class DefaultModel:
    """占位模型（需接入OpenClaw API）"""
    def generate(self, prompt: str, context: dict) -> str:
        raise NotImplementedError("请接入OpenClaw API")
