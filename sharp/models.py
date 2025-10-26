from dataclasses import dataclass

@dataclass
class RegisteredNode:
    name: str
    params: dict
    cls: type