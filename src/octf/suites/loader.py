"""
Loader: 场景加载器，从文件系统加载场景和技能包
"""

from pathlib import Path
from typing import Iterator

from octf.core.scenario import Scenario
from octf.suites.package import SkillPackage


class Loader:
    """
    场景加载器（对应 pytest test discovery）
    
    从指定目录扫描并加载所有技能包/场景
    """
    
    def __init__(self, base_path: str | Path):
        self.base_path = Path(base_path)
        if not self.base_path.exists():
            self.base_path.mkdir(parents=True, exist_ok=True)

    def discover_scenarios(self, pattern: str = "*.yaml") -> Iterator[Scenario]:
        """发现所有匹配pattern的场景文件"""
        for path in self.base_path.rglob(pattern):
            try:
                pkg = SkillPackage.load(path)
                yield from pkg.scenarios
            except Exception as e:
                print(f"Warning: Failed to load {path}: {e}")

    def discover_packages(self, pattern: str = "*.yaml") -> Iterator[SkillPackage]:
        """发现所有技能包"""
        for path in self.base_path.rglob(pattern):
            try:
                yield SkillPackage.load(path)
            except Exception as e:
                print(f"Warning: Failed to load {path}: {e}")

    def load_scenario(self, name: str) -> Scenario | None:
        """按名称加载单个场景（需要name字段唯一）"""
        for scenario in self.discover_scenarios():
            if scenario.name == name:
                return scenario
        return None
