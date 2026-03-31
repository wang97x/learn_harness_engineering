from hello_harness.agents.base import AgentProfile, BaseAgent


class ReActAgent(BaseAgent):
    def __init__(self, name: str = "react-agent") -> None:
        super().__init__(
            name=name,
            profile=AgentProfile(
                strategy="react",
                description=(
                    "You are a ReAct-style agent. Think in short steps, decide whether an "
                    "action is needed, and keep your reasoning grounded in observations. "
                    "When tools are available, alternate between Thought, Action, and Observation."
                ),
                uses_tool_reasoning=True,
            ),
        )

    def build_user_prompt(self, task: str, context: str | None = None) -> str:
        prompt = super().build_user_prompt(task, context)
        return (
            f"{prompt}\n\n"
            "Use this working pattern when helpful:\n"
            "Thought: reason briefly about the next step\n"
            "Action: choose a tool or operation\n"
            "Observation: capture the result before continuing"
        )
