from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any
from uuid import uuid4


@dataclass
class Memory:
    id: str = field(default_factory=lambda: str(uuid4()))

    user_id: str = ""
    agent_id: str = ""
    shared: bool = False

    content: str = ""
    tags: List[str] = field(default_factory=list)
    source: str = "agent"

    importance: float = 0.5
    confidence: float = 1.0

    created_at: datetime = field(default_factory=datetime.utcnow)
    last_accessed: datetime = field(default_factory=datetime.utcnow)
    access_count: int = 0

    metadata: Dict[str, Any] = field(default_factory=dict)

    def touch(self):
        self.last_accessed = datetime.utcnow()
        self.access_count += 1

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "agent_id": self.agent_id,
            "shared": self.shared,
            "content": self.content,
            "tags": self.tags,
            "source": self.source,
            "importance": self.importance,
            "confidence": self.confidence,
            "created_at": self.created_at.isoformat(),
            "last_accessed": self.last_accessed.isoformat(),
            "access_count": self.access_count,
            "metadata": self.metadata,
        }

    @staticmethod
    def from_dict(data):
        return Memory(
            id=data["id"],
            user_id=data["user_id"],
            agent_id=data["agent_id"],
            shared=data["shared"],
            content=data["content"],
            tags=data["tags"],
            source=data["source"],
            importance=data["importance"],
            confidence=data["confidence"],
            created_at=datetime.fromisoformat(data["created_at"]),
            last_accessed=datetime.fromisoformat(data["last_accessed"]),
            access_count=data["access_count"],
            metadata=data["metadata"],
        )
