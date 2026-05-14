from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

from harness.sandbox.policy import ExecutionPolicy

SkillType = Literal["execution", "agent", "method"]


@dataclass(slots=True)
class SkillSpec:
    name: str
    version: str
    description: str
    skill_type: SkillType
    input_schema: dict[str, type] = field(default_factory=dict)
    output_schema: dict[str, type] = field(default_factory=dict)
    risk_level: str = "low"
    maturity_status: str = "prototype"
    execution_policy: ExecutionPolicy = field(default_factory=ExecutionPolicy)

    def validate_input(self, payload: dict[str, Any]) -> None:
        for key, expected in self.input_schema.items():
            if key not in payload:
                raise ValueError(f"Missing input field: {key}")
            if expected is not Any and not isinstance(payload[key], expected):
                raise TypeError(f"Field '{key}' expected {expected}, got {type(payload[key])}")

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError

    def validate_output(self, payload: dict[str, Any]) -> None:
        for key, expected in self.output_schema.items():
            if key not in payload:
                raise ValueError(f"Missing output field: {key}")
            if expected is not Any and not isinstance(payload[key], expected):
                raise TypeError(f"Output '{key}' expected {expected}, got {type(payload[key])}")


class ExecutionSkill(SkillSpec):
    def __init__(self, **kwargs: Any):
        super().__init__(skill_type="execution", **kwargs)


class AgentSkill(SkillSpec):
    def __init__(self, **kwargs: Any):
        super().__init__(skill_type="agent", **kwargs)


class MethodSkill(SkillSpec):
    def __init__(self, **kwargs: Any):
        super().__init__(skill_type="method", **kwargs)
