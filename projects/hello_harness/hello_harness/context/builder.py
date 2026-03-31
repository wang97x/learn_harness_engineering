from dataclasses import dataclass


@dataclass(slots=True)
class ContextConfig:
    strategy: str = "basic"
    max_input_tokens: int = 4096
