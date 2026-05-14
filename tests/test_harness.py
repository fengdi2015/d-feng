from pathlib import Path

from harness.cli import build_registry, execute_workflow, run_command
from harness.core.orchestrator import Orchestrator
from harness.core.router import SkillRouter
from harness.reports.markdown import generate_cli_summary, generate_markdown_report
from harness.sandbox.local_manager import LocalSandboxManager
from harness.skills.real_skills import REAL_WORKFLOW_ORDER


def test_skill_registration():
    r = build_registry()
    assert "geo_dataset_scout" in r.list_skills()


def test_real_skill_registration_ordered_workflow_present():
    r = build_registry(include_real=True)
    for name in REAL_WORKFLOW_ORDER:
        assert name in r.list_skills()


def test_skill_routing():
    router = SkillRouter()
    q = "Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer"
    assert router.route(q) == [
        "geo_dataset_scout",
        "metadata_group_inference",
        "rnaseq_deseq2",
        "evidence_auditor",
    ]


def test_sandbox_run_directory_creation(tmp_path):
    manager = LocalSandboxManager(base_dir=str(tmp_path))
    run_dir = manager.prepare_run_dir("run_001")
    assert (run_dir / "artifacts").exists()
    assert (run_dir / "logs").exists()


def test_orchestrator_mock_workflow(tmp_path):
    r = build_registry()
    flow = SkillRouter().DEFAULT_FLOW
    sandbox = LocalSandboxManager(base_dir=str(tmp_path))
    out = Orchestrator(r, sandbox=sandbox).run(flow, "Study IL-1 fibroblast activation", run_id="run_001")
    assert "mock_analysis" in out["final_context"]
    assert out["trace"][-1]["skill"] == "evidence_auditor"
    assert (Path(out["run_dir"]) / "artifacts" / "evidence_auditor.json").exists()


def test_markdown_report_generation():
    run_result = {"final_context": {"mock_datasets": [], "mock_analysis": {}, "mock_audit": {}}}
    md = generate_markdown_report("Q", ["a", "b"], run_result)
    assert "## Research Question" in md
    assert "## Next Steps" in md


def test_cli_summary_format():
    run_result = {"final_context": {"mock_analysis": {"top_hit": "CXCL1"}}}
    summary = generate_cli_summary("Study IL-1 fibroblast activation", ["geo_dataset_scout", "evidence_auditor"], run_result)
    assert "Research Question:" in summary
    assert "1. geo_dataset_scout" in summary
    assert "Mock Finding:" in summary


def test_run_command_returns_summary_and_report():
    summary, report = run_command("Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer")
    assert "Skills Used:" in summary
    assert "# Biomedical Agent Workflow Report" in report


def test_run_command_real_pipeline_uses_requested_order():
    summary, _ = run_command("Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer", pipeline="real")
    assert "1. pubmed_literature_search" in summary
    assert "10. benchmark_runner" in summary


def test_execute_workflow_returns_run_dir_and_artifacts():
    out = execute_workflow("Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer")
    run_dir = Path(out["run_dir"])
    assert run_dir.exists()
    assert (run_dir / "manifest.json").exists()
    assert (run_dir / "artifacts" / "candidate_datasets.json").exists()
