from dataclasses import dataclass, field


@dataclass
class Room:
    name: str
    position: tuple[int, int]
    exits: dict[str, str] = field(default_factory=dict)
    item: str | None = None
    contains_mishka: bool = False
