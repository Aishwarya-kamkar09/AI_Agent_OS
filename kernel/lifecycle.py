from datetime import datetime
from .memory_object import Memory
from .scorer import MemoryScorer


class MemoryLifecycle:
    @staticmethod
    def touch(memory: Memory):
        memory.last_accessed = datetime.utcnow()
        memory.score = MemoryScorer.decay(memory, memory.last_accessed)

    @staticmethod
    def should_forget(memory: Memory) -> bool:
        return memory.score <= 0.1
