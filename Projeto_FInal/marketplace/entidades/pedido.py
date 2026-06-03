from dataclasses import dataclass, field
from datetime import datetime
from typing import List

from marketplace.entidades.item_pedido import ItemPedido
from marketplace.utils import gerar_id


@dataclass
class Pedido:
    itens: List[ItemPedido]
    comprador_nome: str
    comprador_email: str
    status: str = 'pendente'
    id: str = field(default_factory=gerar_id)
    data_criacao: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        if not self.itens:
            raise ValueError('Pedido deve conter ao menos um item.')
        if not self.comprador_nome or not self.comprador_nome.strip():
            raise ValueError('Nome do comprador nao pode ser vazio.')
        if not self.comprador_email or '@' not in self.comprador_email:
            raise ValueError('Email do comprador invalido.')

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self.itens)

    def __str__(self) -> str:
        return (
            f'Pedido [id={self.id}, comprador={self.comprador_nome}, '
            f'total=R${self.total:.2f}, status={self.status}]'
        )
