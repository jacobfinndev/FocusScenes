from dataclasses import dataclass, field
from typing import List


@dataclass
class Scene:
    title: str
    items: List[str] = field(default_factory=list)
    done: List[bool] = field(default_factory=list)

    def add_item(self, text: str) -> None:
        self.items.append(text)
        self.done.append(False)

    def toggle(self, index: int) -> None:
        if index < 0 or index >= len(self.done):
            raise IndexError("invalid item index")
        self.done[index] = not self.done[index]

    def score(self) -> float:
        total = len(self.done) or 1
        return sum(1 for d in self.done if d) / total

