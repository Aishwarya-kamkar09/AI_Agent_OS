from typing import List
from .base import BaseStorage
from kernel.memory_object import Memory


class InMemoryStorage(BaseStorage):
    def __init__(self):
        self._memories: List[Memory] = []

    def save(self, memory: Memory):
        self._memories.append(memory)

    def all(self) -> List[Memory]:
        return list(self._memories)

    def replace_all(self, memories: List[Memory]):
        self._memories = memories
