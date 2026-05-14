from __future__ import annotations

from typing import Any


def generate_markdown_report(question: str, workflow: list[str], run_result: dict[str, Any]) -> str:
    ctx = run_result["final_context"]
    return "\n".join(
        [
            "# Biomedical Agent Workflow Report",
            "",
            "## Research Question",
            question,
            "",
            "## Parsed Intent",
            "Explore cytokine-linked stromal-immune signaling using mocked workflow inference.",
            "",
            "## Skills Used",
            *[f"- {s}" for s in workflow],
            "",
            "## Mock Dataset Evidence",
            str(ctx.get("mock_datasets", [])),
            "",
            "## Mock Analysis Result",
            str(ctx.get("mock_analysis", {})),
            "",
            "## Evidence Audit",
            str(ctx.get("mock_audit", {})),
            "",
            "## Limitations",
            "- All biological outputs are mocked and not suitable for scientific claims.",
            "",
            "## Next Steps",
            "- Replace mock skills with validated data connectors and statistical methods.",
        ]
    )


def generate_cli_summary(question: str, workflow: list[str], run_result: dict[str, Any]) -> str:
    ctx = run_result["final_context"]
    analysis = ctx.get("mock_analysis", ctx.get("deseq2_result", {}))
    top_hit = analysis.get("top_hit", "NA")
    finding = f"{top_hit} appears upregulated in IL-1-stimulated fibroblast-like samples."
    audit = (
        "This is a mock result. Real GEO metadata, raw counts, batch structure, "
        "and statistical testing are not yet implemented."
    )
    return "\n".join(
        [
            "Research Question:",
            f"{question}.",
            "",
            "Skills Used:",
            *[f"{i}. {name}" for i, name in enumerate(workflow, start=1)],
            "",
            "Mock Finding:",
            finding,
            "",
            "Audit:",
            audit,
        ]
    )
