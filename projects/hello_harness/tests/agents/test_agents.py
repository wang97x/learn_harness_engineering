from hello_harness.agents import PlanSolveAgent, ReActAgent, ReflectionAgent, SimpleAgent


def test_agent_profiles_expose_expected_strategies() -> None:
    assert SimpleAgent().profile.strategy == "simple"
    assert ReActAgent().profile.strategy == "react"
    assert ReflectionAgent().profile.strategy == "reflection"
    assert PlanSolveAgent().profile.strategy == "plan_solve"


def test_specialized_agents_customize_prompts() -> None:
    assert "Thought" in ReActAgent().build_user_prompt("Solve task")
    assert "Reflect" in ReflectionAgent().build_user_prompt("Solve task")
    assert "Phase 1" in PlanSolveAgent().build_user_prompt("Solve task")


def test_all_agents_build_message_pairs() -> None:
    agents = [SimpleAgent(), ReActAgent(), ReflectionAgent(), PlanSolveAgent()]
    for agent in agents:
        messages = agent.build_messages("Summarize the issue", context="Important context")
        assert len(messages) == 2
        assert messages[0]["role"] == "system"
        assert messages[1]["role"] == "user"
