class SkillRouter:
    DEFAULT_FLOW = [
        "geo_dataset_scout",
        "metadata_group_inference",
        "rnaseq_deseq2",
        "evidence_auditor",
    ]

    def route(self, question: str) -> list[str]:
        q = question.lower()
        if any(k in q for k in ["il-1", "cxcl1", "fibroblast", "monocyte", "pancreatic cancer"]):
            return self.DEFAULT_FLOW
        return ["method_scaffold_generator", "evidence_auditor"]
