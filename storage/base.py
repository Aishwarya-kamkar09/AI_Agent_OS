from abc import ABC, abstractmethod
from typing import List
from kernel.memory_object import Memory


class BaseStorage(ABC):

    @abstractmethod
    def save(self, memory: Memory):
        pass

    @abstractmethod
    def all(self) -> List[Memory]:
        pass

    @abstractmethod
    def replace_all(self, memories: List[Memory]):
        pass
