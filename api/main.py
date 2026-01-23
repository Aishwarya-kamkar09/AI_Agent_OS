from fastapi import FastAPI
from api.memory_routes import router
from api.deps import kernel
from services.retrieval import RetrievalService

app = FastAPI(title="Agent Memory OS")

app.state.kernel = kernel
app.state.retriever = RetrievalService(kernel)

app.include_router(router)
