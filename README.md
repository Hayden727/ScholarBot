# ScholarBot

A pragmatic scaffold for a deep research multi-agent system. This repo implements a minimal but extensible architecture aligned to the plan you provided:

- LLM abstraction and MCP client boundary
- Multi-agent orchestration with role-based routing
- Hierarchical planning and replanning hooks
- Memory bus with short-term + long-term store interface
- Research search adapters (arXiv, Semantic Scholar, Crossref) as pluggable tools
- Audit and guard agents to reduce hallucinations
- Report generation pipeline (Markdown and LaTeX stubs)

This is an initial working baseline to iterate from. It focuses on clean interfaces and clear extension points rather than full production integrations.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .

# Run the demo plan (offline)
scholarbot demo --query "Deep research agents for scientific discovery"

# Run the real research scenario demo
scholarbot demo-real --config data/examples/config.jsonc
```

## Config (JSON/JSONC)

Use a JSON or JSONC file to set the provider priority and model configs. Example: `data/examples/config.jsonc`.

```bash
scholarbot demo --query "..." --config data/examples/config.jsonc
```

For provider API keys, use environment variables (recommended):

```bash
export DEEPSEEK_API_KEY="your-key"
export SCHOLARBOT_ENABLE_NET=1
export SERPAPI_API_KEY="your-serpapi-key"
scholarbot demo-real --config data/examples/config.jsonc --focus methods
```

The real demo generates two reports:
- English report: `data/reports/report-*.md`
- Chinese report: `data/reports/report-*.md` (separate file with Chinese title)

References are de-duplicated by DOI/title, sorted by year, and include source type.
References and BibTeX are written to a separate file: `report-*_refs.md`.
Google Scholar results are fetched via SerpAPI when `SERPAPI_API_KEY` is set.

Notifications (optional) can be configured in `notify` to send a webhook or email
after report generation.

## Structure

- `src/scholarbot/core`: core abstractions (LLM, MCP, config, logging)
- `src/scholarbot/planning`: hierarchical planner and plan models
- `src/scholarbot/orchestration`: orchestrator and message bus
- `src/scholarbot/agents`: role-specific agents
- `src/scholarbot/memory`: short-term + long-term store interfaces
- `src/scholarbot/tools`: tool adapters (search, sandbox, storage)
- `src/scholarbot/reporting`: report assembly and LaTeX stub
- `docs/ARCHITECTURE.md`: mapped to the 6-phase plan

## Next steps

- Wire in real LLM providers (OpenAI/Anthropic/DeepSeek) in `core/llm.py`
- Implement MCP client for tool discovery and invocation
- Connect arXiv/S2/Crossref with API keys and real HTTP clients
- Integrate a sandbox backend (Docker/E2B) for safe code execution
- Build HITL dashboard for checkpoint approvals
