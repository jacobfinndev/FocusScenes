import json
from pathlib import Path
from typing import List
from .models import Scene


class Storage:
    def __init__(self, path: Path | None = None):
        self.path = path or Path.home() / ".focus_scenes.json"

    def load(self) -> List[Scene]:
        if not self.path.exists():
            return []
        raw = json.loads(self.path.read_text())
        scenes: List[Scene] = []
        for s in raw:
            scene = Scene(title=s.get("title", ""))
            for i, t in enumerate(s.get("items", [])):
                scene.add_item(t)
                if i < len(s.get("done", [])) and s["done"][i]:
                    scene.toggle(i)
            scenes.append(scene)
        return scenes

    def save(self, scenes: List[Scene]) -> None:
        data = [
            {"title": s.title, "items": s.items, "done": s.done}
            for s in scenes
        ]
        self.path.write_text(json.dumps(data, indent=2))

    def remove(self, index: int) -> bool:
        scenes = self.load()
        if index < 0 or index >= len(scenes):
            return False
        scenes.pop(index)
        self.save(scenes)
        return True
