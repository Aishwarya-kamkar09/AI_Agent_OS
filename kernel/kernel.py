from kernel.lifecycle import MemoryLifecycle
from kernel.memory_object import Memory


class MemoryKernel:
    def __init__(self, store):
        self.store = store

    def store_memory(self, memory: Memory):
        memories = self.store.load()
        memories.append(memory)
        self.store.save(memories)
        return memory

    def retrieve_all(self):
        memories = self.store.load()
        alive = []

        for m in memories:
            MemoryLifecycle.touch(m)
            if not MemoryLifecycle.should_forget(m):
                alive.append(m)

        self.store.save(alive)
        return alive
