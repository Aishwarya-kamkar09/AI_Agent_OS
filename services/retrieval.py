from typing import List
from kernel.memory_object import Memory


class RetrievalService:
    def __init__(self, kernel):
        self.kernel = kernel

    def retrieve(self, user_id, agent_id, query="", tags=None, limit=5):
        memories = self.kernel.retrieve_all()

        memories = [
            m for m in memories
            if m.user_id == user_id and (m.agent_id == agent_id or m.shared)
        ]

        if query:
            memories = [m for m in memories if query.lower() in m.content.lower()]

        if tags:
            memories = [m for m in memories if any(t in m.tags for t in tags)]

        memories.sort(key=lambda m: m.importance, reverse=True)
        return memories[:limit]
