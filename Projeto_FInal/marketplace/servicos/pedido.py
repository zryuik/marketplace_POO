from typing import List

from marketplace.entidades.item_pedido import ItemPedido
from marketplace.entidades.pedido import Pedido
from marketplace.pagamento.base import MetodoPagamento
from marketplace.repositorio.base import Repositorio


class ServicoPedido:

    def __init__(self, repositorio_pedido: Repositorio) -> None:
        self._repositorio = repositorio_pedido

    def criar_pedido(
        self,
        itens: List[ItemPedido],
        comprador_nome: str,
        comprador_email: str,
    ) -> Pedido:
        pedido = Pedido(
            itens=itens,
            comprador_nome=comprador_nome,
            comprador_email=comprador_email,
        )
        self._repositorio.salvar(pedido)
        return pedido

    def processar_pagamento(
        self,
        pedido_id: str,
        metodo: MetodoPagamento,
    ) -> bool:
        pedido = self._repositorio.buscar_por_id(pedido_id)
        if pedido is None:
            raise ValueError('Pedido nao encontrado.')
        if pedido.status != 'pendente':
            raise ValueError('Pedido ja foi processado.')

        sucesso = metodo.processar_pagamento(pedido.total)
        if sucesso:
            pedido.status = 'pago'
            self._repositorio.salvar(pedido)
        return sucesso

    def confirmar_pedido(self, pedido_id: str) -> Pedido:
        pedido = self._repositorio.buscar_por_id(pedido_id)
        if pedido is None:
            raise ValueError('Pedido nao encontrado.')
        if pedido.status != 'pago':
            raise ValueError('Pedido precisa ser pago antes de confirmar.')
        pedido.status = 'confirmado'
        self._repositorio.salvar(pedido)
        return pedido
