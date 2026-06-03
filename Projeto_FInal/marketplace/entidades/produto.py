from dataclasses import dataclass, field

from marketplace.entidades.vendedor import Vendedor
from marketplace.utils import gerar_id


@dataclass
class Produto:
    nome: str
    preco: float
    vendedor: Vendedor
    id: str = field(default_factory=gerar_id)

    def __post_init__(self) -> None:
        if not self.nome or not self.nome.strip():
            raise ValueError('Nome do produto nao pode ser vazio.')
        if self.preco <= 0:
            raise ValueError('Preco do produto deve ser maior que zero.')
        if not isinstance(self.vendedor, Vendedor):
            raise TypeError('Produto deve ter um Vendedor associado (composicao).')

    def __str__(self) -> str:
        return (
            f'Produto [id={self.id}, nome={self.nome}, '
            f'preco=R${self.preco:.2f}, vendedor={self.vendedor.nome}]'
        )
