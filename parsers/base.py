from abc import ABC, abstractmethod
from typing import List, Tuple, Any

class BaseParser(ABC):
    @abstractmethod
    def parse(self, file_path: str) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """Должен вернуть (headers, rows)"""
        pass
