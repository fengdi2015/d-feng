from __future__ import annotations

from pathlib import Path

import streamlit as st

from harness.cli import execute_workflow
from harness.core.router import SkillRouter
from harness.skills.real_skills import REAL_WORKFLOW_ORDER


st.set_page_config(page_title="Life-Science Harness Dev UI", layout="wide")
st.title("Life-Science Agent Harness — Developer UI")

question = st.text_area(
    "Research question",
    value="Study IL-1 fibroblast activation and CXCL1 monocyte recruitment in pancreatic cancer",
    height=140,
)
execution_mode = st.selectbox("Execution mode", ["local", "docker_stub"], index=0)
pipeline = st.selectbox("Pipeline", ["mock", "real"], index=0)

if pipeline == "real":
    selected_workflow = REAL_WORKFLOW_ORDER
else:
    selected_workflow = SkillRouter().route(question)

st.subheader("Workflow timeline")
for idx, skill_name in enumerate(selected_workflow, start=1):
    st.write(f"{idx}. {skill_name}")

if st.button("Run workflow", type="primary"):
    result = execute_workflow(question, pipeline=pipeline)
    run_dir = Path(result["run_dir"])

    st.success(f"Completed run in {execution_mode} mode: {run_dir.name}")

    st.subheader("Logs")
    log_path = run_dir / "logs" / "workflow.log"
    st.code(log_path.read_text() if log_path.exists() else "No logs found")

    st.subheader("Final markdown report")
    st.markdown(result["report"])

    st.subheader("Artifact files")
    artifacts_dir = run_dir / "artifacts"
    artifacts = sorted([p.name for p in artifacts_dir.glob("*")]) if artifacts_dir.exists() else []
    if artifacts:
        st.write(artifacts)
    else:
        st.info("No artifacts found.")
