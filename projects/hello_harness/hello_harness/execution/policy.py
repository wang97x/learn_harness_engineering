from dataclasses import dataclass


@dataclass(slots=True)
class ExecutionPolicy:
    mode: str = "read_only"
    allow_network: bool = False
