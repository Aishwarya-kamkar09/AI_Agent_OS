from datetime import datetime
from kernel.memory_object import Memory


class MemoryScorer:
    DECAY_RATE = 0.01
    REINFORCE_BOOST = 0.1

    @staticmethod
    def decay(memory: Memory, now: datetime):
        hours = (now - memory.last_accessed).total_seconds() / 3600
        memory.importance = max(0.0, memory.importance - hours * MemoryScorer.DECAY_RATE)

    @staticmethod
    def reinforce(memory: Memory):
        memory.importance = min(1.0, memory.importance + MemoryScorer.REINFORCE_BOOST)
