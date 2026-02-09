# Architecture Map

This document maps the 6-phase plan to the current scaffold and extension points.

## Phase 1: Infrastructure and Protocols
- LLM abstraction: `src/scholarbot/core/llm.py`
- MCP boundary: `src/scholarbot/core/mcp.py`
- State/memory: `src/scholarbot/memory/store.py`
- Environment observer: pending (planned in `src/scholarbot/core/environment.py`)

## Phase 2: Planning and Orchestration
- Hierarchical planning: `src/scholarbot/planning/planner.py`
- Orchestration layer: `src/scholarbot/orchestration/orchestrator.py`
- Role prompts: defined in each agent class
- Replanning loop: TODO in orchestrator

## Phase 3: Retrieval and Synthesis
- arXiv/S2/Crossref adapters: `src/scholarbot/tools/search/`
- Recursive search: TODO `src/scholarbot/knowledge/recursive_search.py`
- Content normalization: TODO `src/scholarbot/knowledge/normalize.py`
- Cross-validation: TODO `src/scholarbot/agents/audit_agent.py`

## Phase 4: Code Execution
- Sandbox adapter: `src/scholarbot/tools/sandbox/docker.py` (placeholder)
- mle-solver: TODO `src/scholarbot/agents/code_agent.py`
- Data pipeline: TODO `src/scholarbot/knowledge/data_quality.py`

## Phase 5: Report Generation
- Markdown report: `src/scholarbot/reporting/reporter.py`
- LaTeX: TODO `src/scholarbot/reporting/latex.py`
- Mock review: TODO `src/scholarbot/agents/review_agent.py`

## Phase 6: HITL + Monitoring + Evolution
- HITL dashboard: TODO `src/scholarbot/tools/storage/workflow.py`
- Benchmarks: TODO `src/scholarbot/knowledge/benchmarks.py`
- Cost monitoring: TODO `src/scholarbot/core/costs.py`
- Feedback loop: TODO `src/scholarbot/knowledge/feedback.py`
