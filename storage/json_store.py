import json
from pathlib import Path
from kernel.memory_object import Memory


class JSONMemoryStore:
    def __init__(self, path="data/memories.json"):
        self.path = Path(path)
        self.path.parent.mkdir(exist_ok=True)

    def load(self):
        if not self.path.exists():
            return []
        raw = json.loads(self.path.read_text())
        return [Memory.from_dict(m) for m in raw]

    def save(self, memories):
        self.path.write_text(
            json.dumps([m.to_dict() for m in memories], indent=2)
        )
