from __future__ import annotations

from typing import Any

from harness.core.skill_spec import AgentSkill, ExecutionSkill, MethodSkill


class PubMedLiteratureSearchSkill(AgentSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        q = payload["question"]
        return {"literature_hits": [{"pmid": "00000000", "title": f"Mock paper for: {q}"}]}


class GEODatasetSearchSkill(AgentSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"geo_hits": [{"accession": "GSE000001", "summary": "Mock GEO hit"}]}


class GEOMetadataParserSkill(MethodSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"geo_metadata": {"samples": 12, "platform": "GPL0000"}}


class MetadataGroupInferenceLLMSkill(AgentSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"metadata_groups": {"case": "IL1-high", "control": "IL1-low", "llm_assisted": True}}


class CountMatrixDownloaderSkill(ExecutionSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"count_matrix_path": "mock://counts.tsv", "download_status": "mocked"}


class DESeq2ExecutionSkill(MethodSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"deseq2_result": {"top_hit": "CXCL1", "log2fc": 1.7, "padj": 0.003}}


class PathwayEnrichmentSkill(MethodSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"pathway_enrichment": [{"term": "Inflammatory Response", "fdr": 0.01}]}


class EvidenceAuditorSkill(ExecutionSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"evidence_audit": {"confidence": "moderate", "limitations": ["Mock inputs used"]}}


class MethodScaffoldGeneratorSkill(MethodSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"method_scaffold_v2": "Drafted reproducible method scaffold from workflow outputs."}


class BenchmarkRunnerSkill(ExecutionSkill):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"benchmark": {"runtime_sec": 2.1, "status": "mocked"}}


REAL_WORKFLOW_ORDER = [
    "pubmed_literature_search",
    "geo_dataset_search",
    "geo_metadata_parser",
    "metadata_group_inference_llm",
    "count_matrix_downloader",
    "deseq2_execution",
    "pathway_enrichment",
    "evidence_auditor_real",
    "method_scaffold_generator_real",
    "benchmark_runner",
]


def build_real_skills() -> list:
    return [
        PubMedLiteratureSearchSkill(name="pubmed_literature_search", version="0.1.0", description="PubMed literature search", input_schema={"question": str}, output_schema={"literature_hits": list}),
        GEODatasetSearchSkill(name="geo_dataset_search", version="0.1.0", description="Search GEO datasets", input_schema={"question": str}, output_schema={"geo_hits": list}),
        GEOMetadataParserSkill(name="geo_metadata_parser", version="0.1.0", description="Parse GEO metadata", input_schema={"question": str}, output_schema={"geo_metadata": dict}),
        MetadataGroupInferenceLLMSkill(name="metadata_group_inference_llm", version="0.1.0", description="Infer metadata groups with LLM support", input_schema={"question": str}, output_schema={"metadata_groups": dict}),
        CountMatrixDownloaderSkill(name="count_matrix_downloader", version="0.1.0", description="Download count matrices", input_schema={"question": str}, output_schema={"count_matrix_path": str, "download_status": str}),
        DESeq2ExecutionSkill(name="deseq2_execution", version="0.1.0", description="Run DESeq2/pyDESeq2", input_schema={"question": str}, output_schema={"deseq2_result": dict}),
        PathwayEnrichmentSkill(name="pathway_enrichment", version="0.1.0", description="Run pathway enrichment", input_schema={"question": str}, output_schema={"pathway_enrichment": list}),
        EvidenceAuditorSkill(name="evidence_auditor_real", version="0.1.0", description="Audit evidence", input_schema={"question": str}, output_schema={"evidence_audit": dict}),
        MethodScaffoldGeneratorSkill(name="method_scaffold_generator_real", version="0.1.0", description="Generate method scaffold", input_schema={"question": str}, output_schema={"method_scaffold_v2": str}),
        BenchmarkRunnerSkill(name="benchmark_runner", version="0.1.0", description="Run benchmark", input_schema={"question": str}, output_schema={"benchmark": dict}),
    ]
