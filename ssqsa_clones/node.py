from dataclasses import dataclass, field


@dataclass
class Node:
    type: str
    text: str = ""
    line: int = 0
    column: int = 0
    children: list = field(default_factory=list)