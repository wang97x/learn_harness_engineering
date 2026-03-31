from abc import ABC
from dataclasses import dataclass, field


@dataclass(slots=True)
class AgentProfile:
    strategy: str = "simple"
    description: str = ""
    supports_planning: bool = False
    supports_reflection: bool = False
    uses_tool_reasoning: bool = False


@dataclass(slots=True)
class BaseAgent(ABC):
    name: str
    profile: AgentProfile = field(default_factory=AgentProfile)

    def build_system_prompt(self) -> str:
        return self.profile.description.strip()

    def build_user_prompt(self, task: str, context: str | None = None) -> str:
        task = task.strip()
        if not context:
            return f"Task:\n{task}"
        return f"Context:\n{context.strip()}\n\nTask:\n{task}"

    def build_messages(self, task: str, context: str | None = None) -> list[dict[str, str]]:
        return [
            {"role": "system", "content": self.build_system_prompt()},
            {"role": "user", "content": self.build_user_prompt(task, context)},
        ]
