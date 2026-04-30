"""
Base Assertion: 断言基类
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass
class AssertionResult:
    """断言结果"""
    name: str
    passed: bool
    message: str = ""


class Assertion(ABC):
    """
    断言基类（对应 junit Assertion / pytest assert）
    
    所有输出验证器都继承自此类
    """
    
    name: str = "base"
    
    @abstractmethod
    def check(self, output: str, context: dict[str, Any]) -> AssertionResult:
        """执行断言检查"""
        pass
    
    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}>"


class CompositeAssertion(Assertion):
    """组合断言（AND/OR逻辑）"""
    
    def __init__(self, assertions: list[Assertion], mode: str = "AND"):
        self.assertions = assertions
        self.mode = mode  # "AND" or "OR"
        self.name = f"composite_{mode.lower()}"
    
    def check(self, output: str, context: dict[str, Any]) -> AssertionResult:
        results = [a.check(output, context) for a in self.assertions]
        
        if self.mode == "AND":
            passed = all(r.passed for r in results)
            failed = [r for r in results if not r.passed]
            msg = f"{len(failed)} assertion(s) failed" if failed else "all passed"
        else:  # OR
            passed = any(r.passed for r in results)
            msg = "at least one passed" if passed else "all failed"
        
        return AssertionResult(name=self.name, passed=passed, message=msg)
