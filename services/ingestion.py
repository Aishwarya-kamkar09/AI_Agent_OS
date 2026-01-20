from kernel.kernel import MemoryKernel
from kernel.memory_object import MemoryType


class IngestionService:
    def __init__(self, kernel: MemoryKernel):
        self.kernel = kernel

    def ingest(self, content: str, type: str, metadata=None):
        return self.kernel.store(content, MemoryType(type), metadata)
