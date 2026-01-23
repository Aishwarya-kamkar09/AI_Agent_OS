import json
from pathlib import Path
from typing import List
from kernel.memory_object import Memory


class InMemoryStorage:
    """
    Persistent local storage (JSON-based).
    MVP replacement for DB.
    """

    def __init__(self, file_path: str = "memory_store.json"):
        self.file = Path(file_path)
        self._memories: List[Memory] = self._load()

    def _load(self) -> List[Memory]:
        if not self.file.exists():
            return []

        raw = json.loads(self.file.read_text())
        return [Memory.from_dict(m) for m in raw]

    def _save(self):
        self.file.write_text(
            json.dumps(
                [m.to_dict() for m in self._memories],
                indent=2
            )
        )

    def save(self, memory: Memory):
        self._memories.append(memory)
        self._save()

    def all(self) -> List[Memory]:
        return self._memories

    def replace_all(self, memories: List[Memory]):
        self._memories = memories
        self._save()
