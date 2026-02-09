from __future__ import annotations

from typing import Any, Dict, List, Tuple
import re


def normalize_sources(artifacts: Dict[str, Any]) -> List[Dict[str, str]]:
    sources: List[Dict[str, str]] = []
    for item in artifacts.get("arxiv", []):
        title = item.get("title") or "Untitled arXiv paper"
        url = item.get("id") or ""
        published = item.get("published") or ""
        year = _extract_year(published)
        authors = item.get("authors") or []
        sources.append(
            {
                "title": title,
                "url": url,
                "origin": "arXiv",
                "year": year,
                "authors": authors,
            }
        )
    for item in artifacts.get("semantic_scholar", []):
        title = item.get("title") or "Untitled S2 paper"
        paper_id = item.get("paperId") or ""
        url = f"https://www.semanticscholar.org/paper/{paper_id}" if paper_id else ""
        year = item.get("year")
        authors = [a.get("name") for a in item.get("authors", []) if a.get("name")]
        sources.append(
            {
                "title": title,
                "url": url,
                "origin": "Semantic Scholar",
                "year": _safe_year(year),
                "authors": authors,
            }
        )
    for item in artifacts.get("crossref", []):
        titles = item.get("title") or []
        title = titles[0] if titles else "Untitled Crossref entry"
        doi = item.get("DOI") or ""
        url = f"https://doi.org/{doi}" if doi else ""
        year = _year_from_crossref(item)
        authors = _authors_from_crossref(item)
        sources.append(
            {
                "title": title,
                "url": url,
                "origin": "Crossref",
                "doi": doi,
                "year": year,
                "authors": authors,
            }
        )
    for item in artifacts.get("google_scholar", []):
        title = item.get("title") or "Untitled Google Scholar entry"
        link = item.get("link") or ""
        year = _extract_year(item.get("publication_info", {}).get("summary", ""))
        authors = _authors_from_scholar(item)
        sources.append(
            {
                "title": title,
                "url": link,
                "origin": "Google Scholar",
                "year": year,
                "authors": authors,
            }
        )
    return sources


def format_sources(sources: List[Dict[str, str]]) -> List[str]:
    lines = []
    for idx, source in enumerate(sources, start=1):
        title = source.get("title", "Untitled")
        url = source.get("url", "")
        origin = source.get("origin", "")
        year = source.get("year", "")
        year_str = f"{year}" if year else "n.d."
        if url:
            lines.append(f"[{idx}] {title} ({origin}, {year_str}) {url}")
        else:
            lines.append(f"[{idx}] {title} ({origin}, {year_str})")
    return lines


def dedupe_and_sort_sources(sources: List[Dict[str, str]]) -> List[Dict[str, str]]:
    seen: Dict[str, Dict[str, str]] = {}
    for source in sources:
        doi = (source.get("doi") or "").strip().lower()
        title_key = _normalize_title(source.get("title", ""))
        key = doi or title_key
        if not key:
            key = f"unknown-{len(seen)+1}"
        if key not in seen:
            seen[key] = source
        else:
            seen[key] = _merge_sources(seen[key], source)
    deduped = list(seen.values())
    deduped.sort(key=lambda s: (s.get("year") or 0), reverse=True)
    return deduped


def build_bibtex_entries(sources: List[Dict[str, str]]) -> List[str]:
    entries = []
    for source in sources:
        title = source.get("title", "Untitled")
        year = source.get("year") or "????"
        authors = source.get("authors") or []
        author_field = " and ".join(authors) if authors else "Unknown"
        doi = source.get("doi") or ""
        url = source.get("url") or ""
        origin = source.get("origin") or "source"
        key_base = _normalize_key(authors[0] if authors else title)
        key = f"{key_base}{year}"
        fields = [
            f"  title = {{{title}}}",
            f"  author = {{{author_field}}}",
            f"  year = {{{year}}}",
            f"  note = {{{origin}}}",
        ]
        if doi:
            fields.append(f"  doi = {{{doi}}}")
        if url:
            fields.append(f"  url = {{{url}}}")
        entry = "@article{" + key + ",\n" + ",\n".join(fields) + "\n}"
        entries.append(entry)
    return entries


def _normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", title.lower()).strip()


def _normalize_key(text: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "", text)
    return cleaned[:20].lower() or "ref"


def _merge_sources(a: Dict[str, str], b: Dict[str, str]) -> Dict[str, str]:
    merged = dict(a)
    for key, value in b.items():
        if not merged.get(key) and value:
            merged[key] = value
        if key == "authors" and value:
            merged_authors = list(dict.fromkeys((merged.get("authors") or []) + value))
            merged["authors"] = merged_authors
    return merged


def _extract_year(text: str) -> int | None:
    if not text:
        return None
    match = re.search(r"(19|20)\\d{2}", text)
    return int(match.group(0)) if match else None


def _safe_year(value: Any) -> int | None:
    try:
        return int(value)
    except Exception:
        return None


def _year_from_crossref(item: Dict[str, Any]) -> int | None:
    issued = item.get("issued", {}).get("date-parts", [])
    if issued and issued[0]:
        return _safe_year(issued[0][0])
    return None


def _authors_from_crossref(item: Dict[str, Any]) -> List[str]:
    authors = []
    for author in item.get("author", []) or []:
        given = author.get("given", "")
        family = author.get("family", "")
        name = " ".join(part for part in [given, family] if part)
        if name:
            authors.append(name)
    return authors


def _authors_from_scholar(item: Dict[str, Any]) -> List[str]:
    summary = item.get("publication_info", {}).get("summary", "")
    if not summary:
        return []
    # Heuristic: authors are typically before the first '-' in the summary.
    parts = summary.split("-")
    if not parts:
        return []
    authors_part = parts[0].strip()
    if not authors_part:
        return []
    return [a.strip() for a in authors_part.split(",") if a.strip()]
