from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class OrchestratorConfig:
    name: str = "default"
    options: dict[str, Any] | None = None
