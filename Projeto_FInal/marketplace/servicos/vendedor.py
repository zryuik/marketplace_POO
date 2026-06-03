from typing import List

from marketplace.entidades.vendedor import Vendedor
from marketplace.repositorio.base import Repositorio


class ServicoVendedor:

    def __init__(self, repositorio_vendedor: Repositorio) -> None:
        self._repositorio = repositorio_vendedor

    def criar_vendedor(self, nome: str, email: str) -> Vendedor:
        vendedor = Vendedor(nome=nome, email=email)
        self._repositorio.salvar(vendedor)
        return vendedor

    def listar_vendedores(self) -> List[Vendedor]:
        return self._repositorio.listar_todos()

    def buscar_por_id(self, vendedor_id: str) -> Vendedor:
        vendedor = self._repositorio.buscar_por_id(vendedor_id)
        if vendedor is None:
            raise ValueError('Vendedor nao encontrado.')
        return vendedor
