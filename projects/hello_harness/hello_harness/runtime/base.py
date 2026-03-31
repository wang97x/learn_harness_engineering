from dataclasses import dataclass


@dataclass(slots=True)
class RuntimeConfig:
    provider: str = "mock"
    model: str = "demo-model"
    streaming: bool = False
