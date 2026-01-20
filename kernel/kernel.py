# import uuid
# from datetime import datetime
# from typing import List

# from .memory_object import Memory, MemoryType
# from .scorer import MemoryScorer
# from .lifecycle import MemoryLifecycle


# class MemoryKernel:
#     def __init__(self, storage):
#         self.storage = storage

#     def store(self, content: str, type: MemoryType, metadata=None) -> Memory:
#         memory = Memory(
#             id=str(uuid.uuid4()),
#             content=content,
#             type=type,
#             metadata=metadata or {},
#         )
#         memory.score = MemoryScorer.initial_score(memory)
#         self.storage.save(memory)
#         return memory

#     def retrieve(self, query: str = "") -> List[Memory]:
#         memories = self.storage.all()

#         for m in memories:
#             MemoryLifecycle.touch(m)

#         memories = [m for m in memories if not MemoryLifecycle.should_forget(m)]
#         self.storage.replace_all(memories)

#         if query:
#             memories = [m for m in memories if query.lower() in m.content.lower()]

#         return sorted(memories, key=lambda m: m.score, reverse=True)





from typing import List
from kernel.memory_object import Memory


class MemoryKernel:
    def __init__(self):
        self._memories: List[Memory] = []

    def store(self, content: str, tags: List[str]) -> Memory:
        memory = Memory(content=content, tags=tags)
        self._memories.append(memory)
        return memory

    def all(self) -> List[Memory]:
        return self._memories
