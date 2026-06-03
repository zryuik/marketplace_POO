from dataclasses import dataclass

from marketplace.entidades.produto import Produto


@dataclass
class ItemPedido:
    produto: Produto
    quantidade: int

    def __post_init__(self) -> None:
        if not isinstance(self.produto, Produto):
            raise TypeError('ItemPedido deve conter um Produto (composicao).')
        if self.quantidade <= 0:
            raise ValueError('Quantidade deve ser maior que zero.')

    @property
    def subtotal(self) -> float:
        return self.produto.preco * self.quantidade

    def __str__(self) -> str:
        return f'{self.quantidade}x {self.produto.nome} (R${self.subtotal:.2f})'
