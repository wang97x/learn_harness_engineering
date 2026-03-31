from hello_harness.agents.base import AgentProfile, BaseAgent


class SimpleAgent(BaseAgent):
    def __init__(self, name: str = "simple-agent") -> None:
        super().__init__(
            name=name,
            profile=AgentProfile(
                strategy="simple",
                description=(
                    "You are a direct task-solving agent. Read the task carefully, "
                    "use the available context, and produce the clearest possible answer "
                    "without adding unnecessary reasoning scaffolding."
                ),
            ),
        )
