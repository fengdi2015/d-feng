from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


class LocalSandboxManager:
    def __init__(self, base_dir: str = "runs") -> None:
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def next_run_id(self) -> str:
        existing = sorted(p.name for p in self.base_dir.glob("run_*") if p.is_dir())
        if not existing:
            return "run_001"
        last = existing[-1]
        try:
            n = int(last.split("_")[-1]) + 1
        except ValueError:
            n = len(existing) + 1
        return f"run_{n:03d}"

    def prepare_run_dir(self, run_id: str) -> Path:
        run_dir = self.base_dir / run_id
        (run_dir / "artifacts").mkdir(parents=True, exist_ok=True)
        (run_dir / "logs").mkdir(parents=True, exist_ok=True)
        return run_dir

    def execute_mock(self, run_dir: Path, skill_name: str, payload: dict[str, Any]) -> dict[str, Any]:
        result = {
            "skill": skill_name,
            "status": "ok",
            "timestamp": datetime.now(UTC).isoformat(),
            "payload_snapshot": payload,
        }
        with (run_dir / "logs" / "workflow.log").open("a", encoding="utf-8") as fh:
            fh.write(f"{skill_name}: ok\n")
        (run_dir / "artifacts" / f"{skill_name}.json").write_text(json.dumps(result, indent=2))
        return result

    def collect_artifacts(self, run_dir: Path) -> list[str]:
        artifacts = run_dir / "artifacts"
        return sorted(p.name for p in artifacts.glob("*") if p.is_file())

    def write_manifest(self, run_dir: Path, manifest: dict[str, Any]) -> Path:
        manifest_path = run_dir / "manifest.json"
        manifest_path.write_text(json.dumps(manifest, indent=2))
        return manifest_path
