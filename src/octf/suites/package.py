"""
SkillPackage: 技能包（对应 Test Suite）
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator

from octf.core.scenario import Scenario


@dataclass
class SkillPackage:
    """
    技能包（对应 Test Suite）
    
    一个技能包包含多个调教场景，支持：
    - 场景依赖管理
    - 分类标签筛选
    - YAML/JSON格式序列化
    
    Example:
        pkg = SkillPackage(
            name="文案写作技能",
            version="1.0.0",
            description="AI文案写作场景库",
            scenarios=[...],
            tags=["writing", "creative"],
        )
        pkg.save("skill-package-writing.yaml")
    """
    name: str
    version: str = "0.1.0"
    description: str = ""
    scenarios: list[Scenario] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)

    def __post_init__(self):
        if not self.name:
            raise ValueError("SkillPackage name is required")

    def add(self, scenario: Scenario) -> None:
        """添加场景"""
        self.scenarios.append(scenario)

    def filter(self, tags: list[str]) -> "SkillPackage":
        """按标签筛选场景，返回新的SkillPackage"""
        filtered = [s for s in self.scenarios if any(t in s.tags for t in tags)]
        return SkillPackage(
            name=self.name,
            version=self.version,
            description=self.description,
            scenarios=filtered,
            tags=self.tags,
            metadata=self.metadata,
        )

    def __iter__(self) -> Iterator[Scenario]:
        return iter(self.scenarios)

    def __len__(self) -> int:
        return len(self.scenarios)

    @classmethod
    def load(cls, path_or_name: str | Path) -> "SkillPackage":
        """从YAML/JSON文件加载技能包"""
        path = Path(path_or_name)
        if not path.exists():
            raise FileNotFoundError(f"SkillPackage not found: {path}")
        
        import json
        if path.suffix in (".yaml", ".yml"):
            try:
                import yaml
                with open(path) as f:
                    data = yaml.safe_load(f)
            except ImportError:
                raise ImportError("PyYAML required: pip install pyyaml")
        else:
            with open(path) as f:
                data = json.load(f)
        
        scenarios = [Scenario(**s) for s in data.get("scenarios", [])]
        return cls(
            name=data["name"],
            version=data.get("version", "0.1.0"),
            description=data.get("description", ""),
            scenarios=scenarios,
            tags=data.get("tags", []),
            metadata=data.get("metadata", {}),
        )

    def save(self, path: str | Path) -> None:
        """保存技能包到YAML/JSON文件"""
        path = Path(path)
        data = {
            "name": self.name,
            "version": self.version,
            "description": self.description,
            "scenarios": [
                {
                    "name": s.name,
                    "description": s.description,
                    "prompt": s.prompt,
                    "tags": s.tags,
                }
                for s in self.scenarios
            ],
            "tags": self.tags,
            "metadata": self.metadata,
        }
        
        if path.suffix in (".yaml", ".yml"):
            try:
                import yaml
                with open(path, "w") as f:
                    yaml.dump(data, f, allow_unicode=True)
            except ImportError:
                import json
                with open(path, "w") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
        else:
            import json
            with open(path, "w") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
