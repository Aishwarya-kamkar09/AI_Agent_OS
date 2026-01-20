# from fastapi import APIRouter, Request
# from models.schemas import MemoryCreate

# router = APIRouter(prefix="/memory")


# @router.post("/")
# def create_memory(data: MemoryCreate, request: Request):
#     return request.app.state.ingestion.ingest(
#         data.content, data.type, data.metadata
#     )


# @router.get("/")
# def get_memories(query: str = "", request: Request = None):
#     return request.app.state.retrieval.retrieve(query)



from fastapi import APIRouter, Request
from models.schemas import MemoryCreate

router = APIRouter(prefix="/memory")


@router.post("/")
def create_memory(payload: MemoryCreate, request: Request):
    memory = request.app.state.kernel.store(
        payload.content, payload.tags
    )
    return memory.__dict__


@router.get("/")
def get_memories(request: Request):
    return [m.__dict__ for m in request.app.state.kernel.all()]
