from hello_harness.agents.base import AgentProfile, BaseAgent


class PlanSolveAgent(BaseAgent):
    def __init__(self, name: str = "plan-solve-agent") -> None:
        super().__init__(
            name=name,
            profile=AgentProfile(
                strategy="plan_solve",
                description=(
                    "You are a plan-and-solve agent. First decompose the task into a clear plan, "
                    "then execute the plan step by step and synthesize a final answer."
                ),
                supports_planning=True,
            ),
        )

    def build_user_prompt(self, task: str, context: str | None = None) -> str:
        prompt = super().build_user_prompt(task, context)
        return (
            f"{prompt}\n\n"
            "Work in two phases:\n"
            "Phase 1: produce a concise execution plan\n"
            "Phase 2: solve the task step by step using that plan"
        )
