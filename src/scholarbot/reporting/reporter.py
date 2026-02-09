from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any


class ReportBuilder:
    def __init__(self, base_dir: str = "data/reports") -> None:
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def build_markdown(self, title: str, sections: List[str]) -> str:
        timestamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
        path = self.base_dir / f"report-{timestamp}.md"
        lines = [f"# {title}", ""]
        for section in sections:
            lines.append(section)
            lines.append("")
        path.write_text("\n".join(lines), encoding="utf-8")
        return str(path)

    def build_research_report(
        self,
        title: str,
        scenario: str,
        plan: List[str],
        results: List[str],
        sources: List[str],
        bibtex: List[str],
        base_name: str | None = None,
        preferred_sections: List[str] | None = None,
        include_refs: bool = True,
    ) -> str:
        if base_name:
            filename = f"{base_name}.md"
        else:
            timestamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
            filename = f"report-{timestamp}.md"
        path = self.base_dir / filename
        lines: List[str] = [
            f"# {title}",
            "",
            "## Scenario",
            scenario,
            "",
            "## Plan",
        ]
        lines.extend(plan)
        if preferred_sections:
            lines.extend(["", "## Results"])
            lines.extend(_expand_results(results, preferred_sections))
        else:
            lines.extend(["", "## Results"])
            lines.extend(results)
        if include_refs:
            lines.extend(["", "## References"])
            lines.extend(sources if sources else ["No references."])
            lines.extend(["", "## BibTeX"])
            lines.extend(bibtex if bibtex else ["No BibTeX entries."])
        path.write_text("\n".join(lines), encoding="utf-8")
        return str(path)


def _expand_results(results: List[str], sections: List[str]) -> List[str]:
    text = "\n".join(results).strip()
    if not text:
        return ["No results."]
    expanded: List[str] = []
    for section in sections:
        expanded.extend([f"## {section}", "", text, ""])
    return expanded
