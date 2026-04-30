"""
Latency Assertions: 性能相关断言
"""

from octf.assertions.base import Assertion, AssertionResult


class LatencyBelow(Assertion):
    """断言：响应时间不超过指定阈值（秒）"""
    
    name = "latency_below"
    
    def __init__(self, max_seconds: float):
        self.max_seconds = max_seconds
    
    def check(self, output: str, context: dict) -> AssertionResult:
        latency = context.get("_latency_seconds", 0.0)
        passed = latency <= self.max_seconds
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Latency {latency:.3f}s <= {self.max_seconds}s: {passed}"
        )


class LatencyAbove(Assertion):
    """断言：响应时间不低于指定阈值（秒）"""
    
    name = "latency_above"
    
    def __init__(self, min_seconds: float):
        self.min_seconds = min_seconds
    
    def check(self, output: str, context: dict) -> AssertionResult:
        latency = context.get("_latency_seconds", 0.0)
        passed = latency >= self.min_seconds
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Latency {latency:.3f}s >= {self.min_seconds}s: {passed}"
        )
