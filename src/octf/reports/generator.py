"""
ReportGenerator: 测试报告生成器（对应测试框架的HTMLRunner）
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from octf.core.executor import SuiteResult, ScenarioResult


@dataclass
class Report:
    """报告对象"""
    title: str
    summary: dict[str, Any]
    results: list[ScenarioResult]
    format: str = "html"
    
    def save(self, path: str | Path) -> None:
        """保存报告到文件"""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        if self.format == "json":
            self._save_json(path)
        elif self.format == "html":
            self._save_html(path)
        elif self.format == "markdown":
            self._save_markdown(path)
        else:
            raise ValueError(f"Unknown format: {self.format}")
    
    def _to_dict(self) -> dict:
        return {
            "title": self.title,
            "summary": self.summary,
            "results": [
                {
                    "scenario": r.scenario.name,
                    "description": r.scenario.description,
                    "passed": r.passed,
                    "latency": r.latency_seconds,
                    "errors": r.errors,
                    "assertions": [
                        {"name": a.name, "passed": a.passed, "message": a.message}
                        for a in r.assertion_results
                    ],
                }
                for r in self.results
            ],
        }
    
    def _save_json(self, path: Path) -> None:
        import json
        with open(path, "w") as f:
            json.dump(self._to_dict(), f, ensure_ascii=False, indent=2)
    
    def _save_markdown(self, path: Path) -> None:
        lines = [f"# {self.title}\n"]
        lines.append(f"## Summary\n")
        for k, v in self.summary.items():
            lines.append(f"- **{k}**: {v}")
        lines.append(f"\n## Results\n")
        for r in self.results:
            status = "✅" if r.passed else "❌"
            lines.append(f"{status} **{r.scenario.name}** - {r.latency_seconds:.2f}s")
            for a in r.assertion_results:
                a_status = "✅" if a.passed else "❌"
                lines.append(f"  {a_status} {a.name}: {a.message}")
        with open(path, "w") as f:
            f.write("\n".join(lines))
    
    def _save_html(self, path: Path) -> None:
        summary = self.summary
        rows = []
        for r in self.results:
            status = "pass" if r.passed else "fail"
            rows.append(f"""
            <tr class="{status}">
                <td>{r.scenario.name}</td>
                <td>{r.scenario.description}</td>
                <td class="status">{status.upper()}</td>
                <td>{r.latency_seconds:.3f}s</td>
                <td>{len([a for a in r.assertion_results if a.passed])}/{len(r.assertion_results)}</td>
            </tr>""")
        
        html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{self.title}</title>
<style>
body{{font-family:sans-serif;margin:40px;}}
.passed{{color:#0a0;}} .failed{{color:#c00;}} .status{{font-weight:bold;}}
table{{border-collapse:collapse;width:100%;}}
th,td{{border:1px solid #ddd;padding:8px;text-align:left;}}
th{{background:#f5f5f5;}}
tr.pass{{background:#f8fff8;}} tr.fail{{background:#fff8f8;}}
</style></head><body>
<h1>{self.title}</h1>
<h2>Summary</h2>
<ul>{''.join(f'<li><b>{k}</b>: {v}' for k,v in summary.items())}</ul>
<h2>Results</h2>
<table><thead><tr><th>Scenario</th><th>Description</th><th>Status</th><th>Latency</th><th>Assertions</th></tr></thead>
<tbody>{''.join(rows)}</tbody>
</table></body></html>"""
        with open(path, "w") as f:
            f.write(html)


class ReportGenerator:
    """
    报告生成器（对应 pytest-html / unittest TextTestRunner）
    
    将SuiteResult转换为可读报告
    """
    
    def __init__(self, title: str = "OpenClaw Tuning Report"):
        self.title = title
    
    def generate(self, result: SuiteResult, format: str = "html") -> Report:
        """生成报告"""
        passed = sum(1 for r in result.results if r.passed)
        failed = len(result.results) - passed
        
        summary = {
            "Total": len(result.results),
            "Passed": passed,
            "Failed": failed,
            "Pass Rate": f"{100*passed/len(result.results):.1f}%" if result.results else "N/A",
            "Total Time": f"{result.total_time:.2f}s",
        }
        
        return Report(
            title=self.title,
            summary=summary,
            results=result.results,
            format=format,
        )
    
    def save(self, result: SuiteResult, path: str | Path, format: str = "html") -> None:
        """生成并保存报告"""
        report = self.generate(result, format=format)
        report.save(path)
