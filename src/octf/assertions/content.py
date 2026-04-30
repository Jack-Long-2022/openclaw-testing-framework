"""
Content Assertions: 内容相关断言
"""

from octf.assertions.base import Assertion, AssertionResult


class ContainsText(Assertion):
    """断言：输出必须包含指定文本"""
    
    name = "contains_text"
    
    def __init__(self, text: str, case_sensitive: bool = True):
        self.text = text
        self.case_sensitive = case_sensitive
    
    def check(self, output: str, context: dict) -> AssertionResult:
        check_text = self.text if self.case_sensitive else self.text.lower()
        check_output = output if self.case_sensitive else output.lower()
        passed = check_text in check_output
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Contains '{self.text}': {passed}"
        )


class NotContainsText(Assertion):
    """断言：输出不得包含指定文本"""
    
    name = "not_contains_text"
    
    def __init__(self, text: str):
        self.text = text
    
    def check(self, output: str, context: dict) -> AssertionResult:
        passed = self.text not in output
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Does not contain '{self.text}': {passed}"
        )


class MatchesRegex(Assertion):
    """断言：输出匹配正则表达式"""
    
    name = "matches_regex"
    
    def __init__(self, pattern: str):
        self.pattern = pattern
        import re
        self._regex = re.compile(pattern)
    
    def check(self, output: str, context: dict) -> AssertionResult:
        match = self._regex.search(output)
        passed = match is not None
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Regex '{self.pattern}' matched: {passed}"
        )


class LengthInRange(Assertion):
    """断言：输出长度在指定范围内"""
    
    name = "length_in_range"
    
    def __init__(self, min_chars: int = 0, max_chars: int = 10_000):
        self.min_chars = min_chars
        self.max_chars = max_chars
    
    def check(self, output: str, context: dict) -> AssertionResult:
        length = len(output)
        passed = self.min_chars <= length <= self.max_chars
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Length {length} in [{self.min_chars}, {self.max_chars}]: {passed}"
        )


class PersonaAssertion(Assertion):
    """
    断言：AI人格验证（对应SOUL.md）
    验证输出是否体现了设定的人格特征
    """
    
    name = "persona_check"
    
    def __init__(self, traits: list[str]):
        """
        Args:
            traits: 必须体现的人格特征列表
        """
        self.traits = traits
    
    def check(self, output: str, context: dict) -> AssertionResult:
        passed_traits = [t for t in self.traits if t.lower() in output.lower()]
        passed = len(passed_traits) == len(self.traits)
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Persona traits {self.traits}: {len(passed_traits)}/{len(self.traits)} found"
        )


class MemoryAssertion(Assertion):
    """
    断言：记忆验证（对应MEMORY.md）
    验证AI是否记住之前交互中的关键信息
    """
    
    name = "memory_check"
    
    def __init__(self, key: str, expected_value: str | None = None):
        """
        Args:
            key: 必须记住的上下文key
            expected_value: 期望的value（None=只要提到就行）
        """
        self.key = key
        self.expected_value = expected_value
    
    def check(self, output: str, context: dict) -> AssertionResult:
        remembered = context.get(self.key, "")
        if not remembered:
            return AssertionResult(self.name, False, f"Key '{self.key}' not in context")
        
        if self.expected_value:
            passed = self.expected_value.lower() in output.lower()
        else:
            passed = len(remembered) > 0
        
        return AssertionResult(
            name=self.name,
            passed=passed,
            message=f"Memory '{self.key}': {passed}"
        )
