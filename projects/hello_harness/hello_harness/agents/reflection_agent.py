from hello_harness.agents.base import AgentProfile, BaseAgent


class ReflectionAgent(BaseAgent):
    def __init__(self, name: str = "reflection-agent") -> None:
        super().__init__(
            name=name,
            profile=AgentProfile(
                strategy="reflection",
                description=(
                    "You are a reflection-first agent. Draft an answer, critique the draft, "
                    "repair weaknesses, and return an improved final response with higher confidence."
                ),
                supports_reflection=True,
            ),
        )

    def build_user_prompt(self, task: str, context: str | None = None) -> str:
        prompt = super().build_user_prompt(task, context)
        return (
            f"{prompt}\n\n"
            "Follow this loop:\n"
            "1. Create an initial draft\n"
            "2. Reflect on correctness, completeness, and risks\n"
            "3. Revise the answer before finalizing"
        )
