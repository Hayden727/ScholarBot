from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import List


def write_references_file(
    base_dir: str,
    base_name: str,
    sources: List[str],
    bibtex: List[str],
) -> str:
    path = Path(base_dir)
    path.mkdir(parents=True, exist_ok=True)
    filename = f"{base_name}_refs.md"
    full_path = path / filename
    lines = ["# References", "", "## Reference List"]
    lines.extend(sources if sources else ["No references."])
    lines.extend(["", "## BibTeX"])
    lines.extend(bibtex if bibtex else ["No BibTeX entries."])
    full_path.write_text("\n".join(lines), encoding="utf-8")
    return str(full_path)
