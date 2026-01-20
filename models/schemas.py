# from pydantic import BaseModel
# from typing import Dict, Any, Optional


# class MemoryCreate(BaseModel):
#     content: str
#     type: str
#     metadata: Optional[Dict[str, Any]] = None


# class MemoryResponse(BaseModel):
#     id: str
#     content: str
#     type: str
#     score: float


from pydantic import BaseModel
from typing import List


class MemoryCreate(BaseModel):
    content: str
    tags: List[str]
