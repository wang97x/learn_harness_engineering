from dataclasses import dataclass


@dataclass(slots=True)
class GuardrailResult:
    allowed: bool
    reason: str = ""
