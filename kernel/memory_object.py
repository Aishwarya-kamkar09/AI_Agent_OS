# from dataclasses import dataclass, field
# from enum import Enum
# from datetime import datetime
# from typing import Any, Dict


# class MemoryType(str, Enum):
#     SHORT_TERM = "short_term"
#     LONG_TERM = "long_term"
#     EPISODIC = "episodic"
#     FACT = "fact"


# @dataclass
# class Memory:
#     id: str
#     content: str
#     type: MemoryType
#     metadata: Dict[str, Any] = field(default_factory=dict)
#     score: float = 0.0
#     created_at: datetime = field(default_factory=datetime.utcnow)
#     last_accessed: datetime = field(default_factory=datetime.utcnow)


from uuid import uuid4
from datetime import datetime
from typing import List


class Memory:
    def __init__(self, content: str, tags: List[str]):
        self.id = str(uuid4())
        self.content = content
        self.tags = tags
        self.created_at = datetime.utcnow().isoformat()
