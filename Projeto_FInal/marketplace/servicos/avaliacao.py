from typing import List

from marketplace.entidades.avaliacao import Avaliacao
from marketplace.entidades.produto import Produto
from marketplace.repositorio.base import Repositorio


class ServicoAvaliacao:

    def __init__(self, repositorio_avaliacao: Repositorio) -> None:
        self._repositorio = repositorio_avaliacao

    def criar_avaliacao(
        self,
        produto: Produto,
        comprador_nome: str,
        nota: int,
        comentario: str,
    ) -> Avaliacao:
        avaliacao = Avaliacao(
            produto=produto,
            comprador_nome=comprador_nome,
            nota=nota,
            comentario=comentario,
        )
        self._repositorio.salvar(avaliacao)
        return avaliacao

    def listar_avaliacoes_do_produto(self, produto_id: str) -> List[Avaliacao]:
        return [
            a
            for a in self._repositorio.listar_todos()
            if a.produto.id == produto_id
        ]
