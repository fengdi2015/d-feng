from dataclasses import dataclass, field
from typing import Literal

SandboxType = Literal["local", "docker", "cloud", "hpc"]
NetworkAccess = Literal["none", "allowlist", "full"]


@dataclass(slots=True)
class ExecutionPolicy:
    requires_sandbox: bool = True
    sandbox_type: SandboxType = "local"
    network_access: NetworkAccess = "none"
    allowed_domains: list[str] = field(default_factory=list)
    filesystem_access: list[str] = field(default_factory=lambda: ["read:./data", "write:./runs"])
    max_runtime_minutes: int = 30
    max_memory_gb: float = 4.0
    max_cpu: int = 2
    human_review_required: bool = False
