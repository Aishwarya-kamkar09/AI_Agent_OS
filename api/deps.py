from kernel.kernel import MemoryKernel
from storage.json_store import JSONMemoryStore

store = JSONMemoryStore()
kernel = MemoryKernel(store)
