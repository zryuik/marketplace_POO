from typing import Dict, List, Optional

from marketplace.repositorio.base import Repositorio, T


class RepositorioEmMemoria(Repositorio[T]):

    def __init__(self) -> None:
        self._dados: Dict[str, T] = {}

    def salvar(self, entidade: T) -> None:
        id_entidade = getattr(entidade, 'id', None)
        if id_entidade is None:
            raise AttributeError('Entidade nao possui atributo "id".')
        self._dados[str(id_entidade)] = entidade

    def buscar_por_id(self, id: str) -> Optional[T]:
        return self._dados.get(id)

    def listar_todos(self) -> List[T]:
        return list(self._dados.values())

    def remover(self, id: str) -> bool:
        if id in self._dados:
            del self._dados[id]
            return True
        return False
