from __future__ import annotations

import argparse
import json
from pathlib import Path

from harness.core.orchestrator import Orchestrator
from harness.core.registry import SkillRegistry
from harness.core.router import SkillRouter
from harness.reports.markdown import generate_cli_summary, generate_markdown_report
from harness.sandbox.local_manager import LocalSandboxManager
from harness.skills.mock_skills import build_default_skills
from harness.skills.real_skills import REAL_WORKFLOW_ORDER, build_real_skills


def build_registry(include_real: bool = False) -> SkillRegistry:
    registry = SkillRegistry()
    for skill in build_default_skills():
        registry.register(skill)
    if include_real:
        for skill in build_real_skills():
            registry.register(skill)
    return registry


def execute_workflow(question: str, pipeline: str = "mock") -> dict:
    use_real = pipeline == "real"
    registry = build_registry(include_real=use_real)
    router = SkillRouter()
    sandbox = LocalSandboxManager(base_dir="runs")
    run_id = sandbox.next_run_id()
    workflow = REAL_WORKFLOW_ORDER if use_real else router.route(question)
    result = Orchestrator(registry, sandbox=sandbox).run(workflow, question, run_id=run_id)
    report = generate_markdown_report(question, workflow, result)

    run_dir = Path(result["run_dir"])
    (run_dir / "report.md").write_text(report)

    ctx = result["final_context"]
    (run_dir / "artifacts" / "candidate_datasets.json").write_text(json.dumps(ctx.get("mock_datasets", ctx.get("geo_hits", [])), indent=2))
    (run_dir / "artifacts" / "evidence_audit.json").write_text(json.dumps(ctx.get("mock_audit", ctx.get("evidence_audit", {})), indent=2))
    analysis = ctx.get("mock_analysis", ctx.get("deseq2_result", {}))
    (run_dir / "artifacts" / "mock_deg_results.csv").write_text(
        "gene,log2fc,padj\n"
        f"{analysis.get('top_hit','NA')},{analysis.get('log2fc','NA')},{analysis.get('padj','NA')}\n"
    )

    sandbox.write_manifest(
        run_dir,
        {
            "run_id": run_id,
            "question": question,
            "pipeline": pipeline,
            "workflow": workflow,
            "artifacts": sandbox.collect_artifacts(run_dir),
            "report": "report.md",
            "log": "logs/workflow.log",
        },
    )
    summary = generate_cli_summary(question, workflow, result)
    return {
        "summary": summary,
        "report": report,
        "run_dir": str(run_dir),
        "workflow": workflow,
        "trace": result.get("trace", []),
        "context": ctx,
    }


def run_command(question: str, pipeline: str = "mock") -> tuple[str, str]:
    out = execute_workflow(question, pipeline=pipeline)
    return out["summary"], out["report"]


def main() -> None:
    parser = argparse.ArgumentParser(prog="harness")
    sub = parser.add_subparsers(dest="cmd", required=True)
    run_parser = sub.add_parser("run")
    run_parser.add_argument("--question", required=True)
    run_parser.add_argument("--pipeline", choices=["mock", "real"], default="mock")
    args = parser.parse_args()

    if args.cmd == "run":
        summary, _ = run_command(args.question, pipeline=args.pipeline)
        print(summary)


if __name__ == "__main__":
    main()
