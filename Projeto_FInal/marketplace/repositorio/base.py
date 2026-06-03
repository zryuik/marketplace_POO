from abc import ABC, abstractmethod
from typing import Generic, List, Optional, TypeVar

T = TypeVar('T')


class Repositorio(ABC, Generic[T]):

    @abstractmethod
    def salvar(self, entidade: T) -> None:
        raise NotImplementedError

    @abstractmethod
    def buscar_por_id(self, id: str) -> Optional[T]:
        raise NotImplementedError

    @abstractmethod
    def listar_todos(self) -> List[T]:
        raise NotImplementedError

    @abstractmethod
    def remover(self, id: str) -> bool:
        raise NotImplementedError
