from __future__ import annotations

from scholarbot.agents.base import AgentResult
from scholarbot.core.llm import LLMClient, Message
from scholarbot.planning.models import PlanStep
from scholarbot.reporting.reporter import ReportBuilder
from scholarbot.reporting.references import write_references_file
import re

from scholarbot.utils.citations import format_sources, build_bibtex_entries
from scholarbot.utils.notify import NotificationConfig, send_email, send_webhook


class ReportAgent:
    name = "report"

    def __init__(self, builder: ReportBuilder, llm: LLMClient, notify: NotificationConfig) -> None:
        self.builder = builder
        self.llm = llm
        self.notify = notify

    def execute(self, step: PlanStep) -> AgentResult:
        context = step.metadata.get("context", {})
        scenario = step.metadata.get("scenario", "Research scenario")
        plan_lines = context.get("plan_lines", [])
        results_lines = context.get("history", [])
        analysis_text = context.get("artifacts", {}).get("analysis")
        if analysis_text:
            results_lines = [analysis_text] + results_lines
        sources = context.get("sources", [])
        focus = step.metadata.get("focus", "methods")
        bibtex = build_bibtex_entries(sources)
        base_name = f"report-{_slugify(scenario)}"
        references_path = write_references_file(
            base_dir=str(self.builder.base_dir),
            base_name=base_name,
            sources=format_sources(sources),
            bibtex=bibtex,
        )
        report_path = self.builder.build_research_report(
            title=step.title,
            scenario=scenario,
            plan=plan_lines,
            results=results_lines,
            sources=format_sources(sources),
            bibtex=bibtex,
            base_name=base_name,
            include_refs=False,
        )
        zh_report_path = self._build_chinese_report(
            scenario=scenario,
            plan_lines=plan_lines,
            results_lines=results_lines,
            sources=sources,
            focus=focus,
            bibtex=bibtex,
            base_name=f"{base_name}_CN",
        )
        summary = f"Draft report written to {report_path}"
        self._notify(report_path, zh_report_path, references_path)
        return AgentResult(
            agent=self.name,
            summary=summary,
            artifacts={
                "report": report_path,
                "report_zh": zh_report_path,
                "references": references_path,
            },
        )

    def _build_chinese_report(
        self,
        scenario: str,
        plan_lines: list[str],
        results_lines: list[str],
        sources: list[dict],
        focus: str,
        bibtex: list[str],
        base_name: str,
    ) -> str:
        source_lines = format_sources(sources)
        messages = [
            Message(role="system", content="You are a bilingual academic writer."),
            Message(
                role="user",
                content=(
                    "Generate a detailed Chinese academic-style report using the inputs below.\n"
                    "Keep citation markers like [1] in place.\n"
                    "Use section headings including: 摘要, 研究现状, 方法对比, 证据图谱, 结果, 风险, 研究空白, 局限, 未来工作.\n"
                    f"Focus extra detail on: {focus}.\n\n"
                    f"Scenario:\n{scenario}\n\n"
                    f"Plan:\n" + "\n".join(plan_lines) + "\n\n"
                    f"Results (English):\n" + "\n".join(results_lines) + "\n\n"
                    f"References:\n" + "\n".join(source_lines)
                ),
            ),
        ]
        response = self.llm.complete(messages)
        zh_title = "学术研究报告"
        return self.builder.build_research_report(
            title=zh_title,
            scenario=scenario,
            plan=plan_lines,
            results=[response.content],
            sources=source_lines,
            bibtex=bibtex,
            base_name=base_name,
            include_refs=False,
        )

    def _notify(self, report_path: str, report_zh: str, refs_path: str) -> None:
        payload = {
            "event": "report_completed",
            "report": report_path,
            "report_cn": report_zh,
            "references": refs_path,
        }
        if self.notify.webhook_url:
            try:
                send_webhook(self.notify.webhook_url, payload)
            except Exception:
                pass
        try:
            send_email(
                self.notify,
                subject="ScholarBot report completed",
                body=f"Report: {report_path}\\nChinese: {report_zh}\\nReferences: {refs_path}",
            )
        except Exception:
            pass


def _slugify(text: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9\\u4e00-\\u9fff]+", "-", text).strip("-")
    return slug.lower()[:80] or "untitled"
