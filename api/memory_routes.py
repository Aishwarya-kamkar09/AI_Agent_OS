from fastapi import APIRouter, Request
from models.schemas import MemoryCreate
from kernel.memory_object import Memory

router = APIRouter(prefix="/memory")


@router.post("/")
def create_memory(payload: MemoryCreate, request: Request):
    memory = Memory(
        user_id=payload.user_id,
        agent_id=payload.agent_id,
        content=payload.content,
        tags=payload.tags,
        shared=payload.shared,
    )

    request.app.state.kernel.store_memory(memory)
    return memory.to_dict()


@router.get("/")
def get_memories(request: Request, user_id: str, agent_id: str):
    memories = request.app.state.retriever.retrieve(user_id, agent_id)
    return [m.to_dict() for m in memories]
