# Life-Science Agent Harness (Scaffold)

This repository provides an initial runnable Python scaffold for a biomedical research agent harness.

## Architecture

- `harness.core.skill_spec`: `SkillSpec` base model with input/output validation and typed subclasses:
  - `ExecutionSkill`
  - `AgentSkill`
  - `MethodSkill`
- `harness.core.registry`: `SkillRegistry` for registration, lookup, discovery, and execution.
- `harness.sandbox.policy`: `ExecutionPolicy` for sandbox and runtime controls.
- `harness.sandbox.local_manager`: local sandbox manager for run directories, artifacts, logs, and manifest.
- `harness.skills.mock_skills`: mocked biomedical workflow skills:
  - `geo_dataset_scout`
  - `metadata_group_inference`
  - `rnaseq_deseq2`
  - `evidence_auditor`
  - `method_scaffold_generator`
- `harness.core.router`: routes a question to a skill workflow.
- `harness.core.orchestrator`: executes workflow in order, passing context between skills.
- `harness.reports.markdown`: renders a markdown workflow report.
- `harness.cli`: command-line interface.

## Usage

Install editable package and run:

```bash
pip install -e .
python -m harness.cli run --question "Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer"
```

Each run now creates a structured output folder:

```text
runs/
  run_001/
    manifest.json
    report.md
    artifacts/
      candidate_datasets.json
      mock_deg_results.csv
      evidence_audit.json
    logs/
      workflow.log
```

## Testing

```bash
pytest
```

All analysis is intentionally mocked in this initial scaffold.


### Real pipeline modules (mocked implementations)

You can run a second pipeline (`--pipeline real`) that executes modules in this order:

1. `pubmed_literature_search`
2. `geo_dataset_search`
3. `geo_metadata_parser`
4. `metadata_group_inference_llm`
5. `count_matrix_downloader`
6. `deseq2_execution`
7. `pathway_enrichment`
8. `evidence_auditor_real`
9. `method_scaffold_generator_real`
10. `benchmark_runner`

Run with:

```bash
python -m harness.cli run --pipeline real --question "Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer"
```

## Phase 1 (Required): CLI-first run

```bash
python -m harness.cli run \
  --question "Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer"
```

## Phase 2: Simple Streamlit UI

Run:

```bash
streamlit run src/harness/ui/streamlit_app.py
```

Developer UI includes:
1. Research question text area
2. Execution mode selector (`local`, `docker_stub`)
3. Run button
4. Workflow timeline of selected skills
5. Logs panel
6. Final markdown report viewer
7. Artifact file list
