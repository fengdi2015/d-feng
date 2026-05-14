from __future__ import annotations

from typing import Any

from harness.core.skill_spec import SkillSpec


class SkillRegistry:
    def __init__(self) -> None:
        self._skills: dict[str, SkillSpec] = {}

    def register(self, skill: SkillSpec) -> None:
        self._skills[skill.name] = skill

    def list_skills(self) -> list[str]:
        return sorted(self._skills)

    def get(self, name: str) -> SkillSpec:
        return self._skills[name]

    def find_by_task(self, task: str) -> list[str]:
        task_l = task.lower()
        return [
            s.name
            for s in self._skills.values()
            if any(token in (s.description + " " + s.name).lower() for token in task_l.split())
        ]

    def run_skill(self, name: str, payload: dict[str, Any]) -> dict[str, Any]:
        skill = self.get(name)
        skill.validate_input(payload)
        result = skill.run(payload)
        skill.validate_output(result)
        return result
