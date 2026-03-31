from dataclasses import dataclass


@dataclass(slots=True)
class ToolSpec:
    name: str
    description: str
