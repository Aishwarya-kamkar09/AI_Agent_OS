from pydantic import BaseModel
from typing import List


class MemoryCreate(BaseModel):
    user_id: str
    agent_id: str
    content: str
    tags: List[str]
    shared: bool = False
