"""
Assertions: 预置断言库入口

提供类ctf风格的便捷断言工厂方法
"""

from octf.assertions.base import Assertion, AssertionResult, CompositeAssertion
from octf.assertions.content import (
    ContainsText,
    NotContainsText,
    MatchesRegex,
    LengthInRange,
    PersonaAssertion,
    MemoryAssertion,
)
from octf.assertions.latency import LatencyBelow, LatencyAbove
from octf.assertions.structure import IsValidJSON, HasKeys, HasStructure


class Assertions:
    """
    断言工厂类（提供ctf风格的便捷入口）
    
    Example:
        assertions = [
            Assertions.contains(text="hello"),
            Assertions.length(max=200),
            Assertions.latency(max_seconds=5),
        ]
    """
    
    @staticmethod
    def contains(text: str, case_sensitive: bool = True) -> ContainsText:
        return ContainsText(text=text, case_sensitive=case_sensitive)
    
    @staticmethod
    def not_contains(text: str) -> NotContainsText:
        return NotContainsText(text=text)
    
    @staticmethod
    def matches(pattern: str) -> MatchesRegex:
        return MatchesRegex(pattern=pattern)
    
    @staticmethod
    def length(min: int = 0, max: int = 10000) -> LengthInRange:
        return LengthInRange(min_chars=min, max_chars=max)
    
    @staticmethod
    def latency(max_seconds: float) -> LatencyBelow:
        return LatencyBelow(max_seconds=max_seconds)
    
    @staticmethod
    def persona(traits: list[str]) -> PersonaAssertion:
        return PersonaAssertion(traits=traits)
    
    @staticmethod
    def memory(key: str, value: str | None = None) -> MemoryAssertion:
        return MemoryAssertion(key=key, expected_value=value)
    
    @staticmethod
    def valid_json() -> IsValidJSON:
        return IsValidJSON()
    
    @staticmethod
    def has_keys(keys: list[str]) -> HasKeys:
        return HasKeys(keys=keys)
    
    @staticmethod
    def has_structure(schema: dict) -> HasStructure:
        return HasStructure(schema=schema)
    
    @staticmethod
    def all_of(*assertions: Assertion) -> CompositeAssertion:
        return CompositeAssertion(list(assertions), mode="AND")
    
    @staticmethod
    def any_of(*assertions: Assertion) -> CompositeAssertion:
        return CompositeAssertion(list(assertions), mode="OR")
