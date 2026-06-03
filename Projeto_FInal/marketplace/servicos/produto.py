from typing import List

from marketplace.entidades.produto import Produto
from marketplace.entidades.vendedor import Vendedor
from marketplace.repositorio.base import Repositorio


class ServicoProduto:

    def __init__(self, repositorio_produto: Repositorio) -> None:
        self._repositorio = repositorio_produto

    def criar_produto(self, nome: str, preco: float, vendedor: Vendedor) -> Produto:
        produto = Produto(nome=nome, preco=preco, vendedor=vendedor)
        self._repositorio.salvar(produto)
        return produto

    def listar_produtos(self) -> List[Produto]:
        return self._repositorio.listar_todos()

    def buscar_por_id(self, produto_id: str) -> Produto:
        produto = self._repositorio.buscar_por_id(produto_id)
        if produto is None:
            raise ValueError('Produto nao encontrado.')
        return produto
