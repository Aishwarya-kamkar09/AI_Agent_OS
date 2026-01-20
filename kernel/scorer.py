from datetime import datetime
from .memory_object import Memory


class MemoryScorer:
    @staticmethod
    def initial_score(memory: Memory) -> float:
        base = 1.0

        if memory.type == "fact":
            base += 2.0
        if memory.type == "episodic":
            base += 1.0

        return base

    @staticmethod
    def decay(memory: Memory, now: datetime) -> float:
        age_seconds = (now - memory.last_accessed).total_seconds()
        decay_rate = 0.0001
        return max(0.0, memory.score - age_seconds * decay_rate)
