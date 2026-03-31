from dataclasses import dataclass


@dataclass(slots=True)
class TraceEvent:
    name: str
    payload: dict
