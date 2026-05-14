from __future__ import annotations

from typing import Any

from harness.core.registry import SkillRegistry
from harness.sandbox.local_manager import LocalSandboxManager


class Orchestrator:
    def __init__(self, registry: SkillRegistry, sandbox: LocalSandboxManager | None = None):
        self.registry = registry
        self.sandbox = sandbox

    def run(self, workflow: list[str], question: str, run_id: str | None = None) -> dict[str, Any]:
        context: dict[str, Any] = {"question": question}
        trace: list[dict[str, Any]] = []
        run_dir = None
        if self.sandbox and run_id:
            run_dir = self.sandbox.prepare_run_dir(run_id)

        for name in workflow:
            output = self.registry.run_skill(name, context)
            context.update(output)
            trace.append({"skill": name, "output": output})
            if self.sandbox and run_dir:
                self.sandbox.execute_mock(run_dir, name, output)

        return {"final_context": context, "trace": trace, "run_dir": str(run_dir) if run_dir else None}
