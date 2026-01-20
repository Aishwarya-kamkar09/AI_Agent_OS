from kernel.kernel import MemoryKernel


class RetrievalService:
    def __init__(self, kernel: MemoryKernel):
        self.kernel = kernel

    def retrieve(self, query: str = ""):
        return self.kernel.retrieve(query)
