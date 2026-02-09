# ScholarBot

A multi-agent deep research system for academic discovery and structured reporting.

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-informational)](#license)

Technical Report | Documentation | Demo

ScholarBot expands a seed topic into search strategies, retrieves literature from multiple engines, clusters papers into subtopics, and generates bilingual reports with structured analysis.

![ScholarBot Profile](docs/profile.png)

---

## Announcement

- 2026-02-09 — Added Google Scholar via SerpAPI, query expansion, and subtopic clustering.
- 2026-02-09 — Reports now split references into a separate file and support webhook/email notifications.

---

## Key Techniques

- Query Expansion: LLM generates multi-query search plans and related terms from a single seed.
- Multi-Engine Retrieval: arXiv, Semantic Scholar, Crossref, Google Scholar.
- Subtopic Clustering: LLM clusters retrieved papers into research sub-directions.
- Structured Reporting: Bilingual reports with required sections and subtopic-specific analysis.
- Reference Hygiene: De-duplication by DOI/title and year-sorted references with BibTeX.

---

## Pipeline Diagram

```mermaid
%%{init: {"flowchart": {"curve": "linear"}}}%%
flowchart LR
  A[Seed Topic] --> B[Query Expansion]
  B --> C[Multi-Engine Retrieval]
  C --> D[Dedup + Sort]
  D --> E[Subtopic Clustering]
  E --> F[Structured Analysis]
  F --> G[EN Report]
  F --> H[CN Report]
  F --> I[References + BibTeX]
  G --> J[Webhook/Email Notify]
  H --> J
  I --> J
```

---

## Quickstart

### 1. Create an environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 2. Run a real research demo

```bash
export DEEPSEEK_API_KEY="your-key"
export SCHOLARBOT_ENABLE_NET=1
export SERPAPI_API_KEY="your-serpapi-key"

scholarbot demo-real --config data/examples/config.jsonc \
  --seed "Sparse Computing" \
  --target 120 \
  --per-query 20 \
  --focus methods \
  --min-words 2000
```

---

## Full Pipeline Walk-through

### 0. Prerequisites

- Python 3.10+
- Network access enabled via `SCHOLARBOT_ENABLE_NET=1`
- API keys for DeepSeek and SerpAPI

### 1. Configuration

Use `data/examples/config.jsonc` as a base:

```bash
scholarbot demo-real --config data/examples/config.jsonc
```

### 2. Retrieval

- The system expands the seed topic into multiple queries.
- Each query is searched across all engines.
- Results are deduplicated and sorted by year.

### 3. Analysis

- Papers are clustered into subtopics.
- The report contains required sections including:
  - 研究现状
  - 方法对比
  - 未充分研究方向

### 4. Output

- English report: `data/reports/report-主题.md`
- Chinese report: `data/reports/report-主题_CN.md`
- References + BibTeX: `data/reports/report-主题_refs.md`

---

## Results Snapshot

Add screenshots to `docs/RESULTS.md` after generating reports.

---

## Notifications

Configure optional notifications in the `notify` section:

```jsonc
"notify": {
  "webhook_url": "https://your-webhook-endpoint",
  "email_enabled": false,
  "smtp_host": "",
  "smtp_port": 587,
  "smtp_user": "",
  "smtp_password_env": "SMTP_PASSWORD",
  "email_from": "",
  "email_to": ""
}
```

---

## Repository Overview

| Path | Description |
| --- | --- |
| `src/scholarbot/core` | LLMs, config, logging |
| `src/scholarbot/planning` | Plan models and planning logic |
| `src/scholarbot/orchestration` | Orchestration loop and state |
| `src/scholarbot/agents` | Planner, search, analysis, report agents |
| `src/scholarbot/knowledge` | Query expansion and subtopic clustering |
| `src/scholarbot/tools` | Search adapters and sandbox placeholders |
| `src/scholarbot/reporting` | Report and references writers |
| `docs/ARCHITECTURE.md` | 6‑phase roadmap |

---

## Upcoming Features

- Provider implementations for Anthropic and Ollama
- Rate limiting and caching for large-scale searches
- Embedding-based clustering for higher-quality subtopics
- Docker sandbox for code-based experiments

---

## Contributing

Issues and pull requests are welcome. Please include clear reproduction steps and environment details.

---

## License

MIT (update if you want a different license)
