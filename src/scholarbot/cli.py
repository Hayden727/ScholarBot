from __future__ import annotations

import argparse
import logging

from scholarbot.agents.analysis_agent import AnalysisAgent
from scholarbot.agents.audit_agent import AuditAgent
from scholarbot.agents.guard_agent import GuardAgent
from scholarbot.agents.planner_agent import PlannerAgent
from scholarbot.agents.report_agent import ReportAgent
from scholarbot.agents.search_agent import SearchAgent
from scholarbot.core.config_loader import load_config
from scholarbot.core.llm_factory import build_llm
from scholarbot.utils.notify import NotificationConfig
from scholarbot.core.logging import setup_logging
from scholarbot.orchestration.orchestrator import Orchestrator
from scholarbot.planning.models import Plan, PlanStep
from scholarbot.planning.planner import PlanningAgent
from scholarbot.reporting.reporter import ReportBuilder


def _build_orchestrator(llm, notify: NotificationConfig) -> Orchestrator:
    agents = {
        "planner": PlannerAgent(llm),
        "search": SearchAgent(llm),
        "analysis": AnalysisAgent(llm),
        "audit": AuditAgent(),
        "guard": GuardAgent(mission="Keep aligned to user research goal"),
        "report": ReportAgent(ReportBuilder(), llm, notify),
    }
    return Orchestrator(agents)


def run_demo(query: str, config_path: str | None) -> int:
    config = load_config(config_path)
    _, llm = build_llm(config)
    planning = PlanningAgent(llm)
    planning_result = planning.create_plan(query)
    orchestrator = _build_orchestrator(llm)
    results = orchestrator.run(planning_result.plan)
    print("Plan:")
    for step in planning_result.plan.steps:
        print(f"- {step.title}: {step.description}")
    print("\nResults:")
    for result in results:
        print(f"[{result.agent}] {result.summary}")
    return 0


def run_real_demo(
    config_path: str | None,
    focus: str | None,
    seed: str | None,
    target_count: int | None,
    per_query: int | None,
    min_words: int | None,
) -> int:
    config = load_config(config_path)
    _, llm = build_llm(config)
    notify = NotificationConfig(**config.notify) if config.notify else NotificationConfig()
    focus_area = focus or "methods"
    seed_topic = seed or "Sparse Computing"
    scenario = (
        f"Survey the state of research on {seed_topic}, compare methods across "
        "representative works, and identify under-explored directions."
    )
    target = target_count or 80
    per_q = per_query or 15
    min_w = min_words or 1200
    plan = Plan(
        goal=scenario,
        steps=[
            PlanStep(
                id="step-1",
                title="Define scope",
                description="Define key terms: deep research agents, battery materials, evidence map.",
                success_criteria="Scope and key terms are explicitly listed.",
                fallback="Reduce scope to lithium-ion cathode materials.",
            ),
            PlanStep(
                id="step-2",
                title="Collect sources",
                description="Find recent papers on sparse computing and sparse neural networks.",
                success_criteria="At least 8 sources across AI + materials.",
                fallback="Use broader keywords on LLM agents and materials informatics.",
                depends_on=["step-1"],
                metadata={
                    "query": seed_topic,
                    "target_count": target,
                    "per_query": per_q,
                },
            ),
            PlanStep(
                id="step-3",
                title="Synthesize evidence",
                description="Map findings into evidence categories and identify risks and gaps.",
                success_criteria="Evidence map with 3+ categories and 3+ risks.",
                fallback="Summarize top 3 sources only.",
                depends_on=["step-2"],
                metadata={"focus": focus_area, "min_words": min_w},
            ),
            PlanStep(
                id="step-4",
                title="Write report",
                description="Compile results and references into a markdown report.",
                success_criteria="Markdown report saved to data/reports.",
                fallback="Produce a short summary only.",
                depends_on=["step-3"],
                metadata={"scenario": scenario, "focus": focus_area},
            ),
        ],
    )
    plan_lines = [f"- {step.title}: {step.description}" for step in plan.steps]
    for step in plan.steps:
        step.metadata["plan_lines"] = plan_lines
    orchestrator = _build_orchestrator(llm, notify)
    results = orchestrator.run(plan)
    print("Scenario:")
    print(f"- {scenario}")
    print("\nPlan:")
    for step in plan.steps:
        print(f"- {step.title}: {step.description}")
    print("\nResults:")
    for result in results:
        print(f"[{result.agent}] {result.summary}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="ScholarBot CLI")
    sub = parser.add_subparsers(dest="command")
    demo = sub.add_parser("demo", help="Run offline demo")
    demo.add_argument("--query", required=True)
    demo.add_argument("--config", default=None)
    real_demo = sub.add_parser("demo-real", help="Run real research scenario demo")
    real_demo.add_argument("--config", default=None)
    real_demo.add_argument(
        "--focus",
        default="methods",
        help="Section to emphasize: methods, limitations, experiments, background, results",
    )
    real_demo.add_argument("--seed", default="Sparse Computing")
    real_demo.add_argument("--target", type=int, default=80)
    real_demo.add_argument("--per-query", type=int, default=15)
    real_demo.add_argument("--min-words", type=int, default=1200)

    args = parser.parse_args()
    setup_logging(logging.INFO)

    if args.command == "demo":
        return run_demo(args.query, args.config)
    if args.command == "demo-real":
        return run_real_demo(
            args.config,
            args.focus,
            args.seed,
            args.target,
            args.per_query,
            args.min_words,
        )

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
