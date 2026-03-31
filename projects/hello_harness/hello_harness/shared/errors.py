from dataclasses import dataclass


@dataclass(slots=True)
class HarnessError(Exception):
    message: str
