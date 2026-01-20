# from fastapi import FastAPI
# from storage.in_memory import InMemoryStorage
# from kernel.kernel import MemoryKernel
# from services.ingestion import IngestionService
# from services.retrieval import RetrievalService
# from api.memory_routes import router

# app = FastAPI(title="Agent Memory OS")

# storage = InMemoryStorage()
# kernel = MemoryKernel(storage)

# app.state.ingestion = IngestionService(kernel)
# app.state.retrieval = RetrievalService(kernel)

# app.include_router(router)


from fastapi import FastAPI
from kernel.kernel import MemoryKernel
from api.memory_routes import router

app = FastAPI(title="Agent Memory OS")

kernel = MemoryKernel()
app.state.kernel = kernel

app.include_router(router)
