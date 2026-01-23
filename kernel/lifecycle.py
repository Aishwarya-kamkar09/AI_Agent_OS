from datetime import datetime
from kernel.scorer import MemoryScorer
from kernel.memory_object import Memory


class MemoryLifecycle:
    FORGET_THRESHOLD = 0.2

    @staticmethod
    def touch(memory: Memory):
        now = datetime.utcnow()
        MemoryScorer.decay(memory, now)
        memory.touch()
        MemoryScorer.reinforce(memory)

    @staticmethod
    def should_forget(memory: Memory) -> bool:
        return memory.importance <= MemoryLifecycle.FORGET_THRESHOLD
