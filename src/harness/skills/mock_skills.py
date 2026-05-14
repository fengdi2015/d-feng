from __future__ import annotations

from typing import Any

from harness.core.skill_spec import AgentSkill, ExecutionSkill, MethodSkill


class GeoDatasetScout(AgentSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        q = payload["question"]
        return {"mock_datasets": [{"accession": "GSE000001", "reason": f"Relevant to: {q}"}]}


class MetadataGroupInference(AgentSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"mock_groups": {"case": "IL1-high fibroblast tumors", "control": "IL1-low tumors"}}


class RNASeqDESeq2(MethodSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"mock_analysis": {"top_hit": "CXCL1", "log2fc": 1.7, "padj": 0.003}}


class EvidenceAuditor(ExecutionSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"mock_audit": {"confidence": "moderate", "issues": ["Synthetic evidence only"]}}


class MethodScaffoldGenerator(MethodSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"method_scaffold": "1) collect datasets 2) infer groups 3) run DESeq2 4) audit evidence"}


def build_default_skills() -> list:
    return [
        GeoDatasetScout(
            name="geo_dataset_scout", version="0.1.0", description="Find GEO datasets", input_schema={"question": str}, output_schema={"mock_datasets": list}
        ),
        MetadataGroupInference(
            name="metadata_group_inference", version="0.1.0", description="Infer case/control groups", input_schema={"question": str}, output_schema={"mock_groups": dict}
        ),
        RNASeqDESeq2(
            name="rnaseq_deseq2", version="0.1.0", description="Mock RNA-seq differential analysis", input_schema={"question": str}, output_schema={"mock_analysis": dict}
        ),
        EvidenceAuditor(
            name="evidence_auditor", version="0.1.0", description="Audit evidence quality", input_schema={"question": str}, output_schema={"mock_audit": dict}
        ),
        MethodScaffoldGenerator(
            name="method_scaffold_generator", version="0.1.0", description="Generate high-level method plan", input_schema={"question": str}, output_schema={"method_scaffold": str}
        ),
    ]
