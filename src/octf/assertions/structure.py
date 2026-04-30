"""
Structure Assertions: 输出结构相关断言
"""

from octf.assertions.base import Assertion, AssertionResult
import json


class IsValidJSON(Assertion):
    """断言：输出是合法的JSON"""
    
    name = "valid_json"
    
    def check(self, output: str, context: dict) -> AssertionResult:
        try:
            json.loads(output)
            passed = True
            msg = "Valid JSON"
        except json.JSONDecodeError as e:
            passed = False
            msg = f"Invalid JSON: {e}"
        return AssertionResult(name=self.name, passed=passed, message=msg)


class HasKeys(Assertion):
    """断言：JSON输出包含指定keys"""
    
    name = "has_keys"
    
    def __init__(self, keys: list[str]):
        self.keys = keys
    
    def check(self, output: str, context: dict) -> AssertionResult:
        try:
            data = json.loads(output)
            missing = [k for k in self.keys if k not in data]
            passed = len(missing) == 0
            msg = f"Has keys {self.keys}: {passed}" if passed else f"Missing keys: {missing}"
        except json.JSONDecodeError:
            passed = False
            msg = "Output is not valid JSON"
        return AssertionResult(name=self.name, passed=passed, message=msg)


class HasStructure(Assertion):
    """
    断言：JSON输出结构符合预期（支持嵌套path）
    
    Example:
        assertion = HasStructure({
            "user.name": str,
            "user.age": int,
            "tags": list,
        })
    """
    
    name = "has_structure"
    
    def __init__(self, schema: dict):
        """
        Args:
            schema: dict of {path: expected_type}
                     path格式: "key" 或 "parent.child"
                     expected_type: type或list of types
        """
        self.schema = schema
    
    def check(self, output: str, context: dict) -> AssertionResult:
        try:
            data = json.loads(output)
            errors = []
            
            for path, expected in self.schema.items():
                parts = path.split(".")
                current = data
                
                for part in parts:
                    if not isinstance(current, dict) or part not in current:
                        errors.append(f"Path '{path}' not found")
                        current = None
                        break
                    current = current[part]
                
                if current is not None and not isinstance(current, expected):
                    errors.append(f"Path '{path}' has type {type(current).__name__}, expected {expected}")
            
            passed = len(errors) == 0
            msg = "Structure valid" if passed else f"Errors: {'; '.join(errors)}"
        except Exception as e:
            passed = False
            msg = f"Structure check failed: {e}"
        
        return AssertionResult(name=self.name, passed=passed, message=msg)
