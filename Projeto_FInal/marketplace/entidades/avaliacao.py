from dataclasses import dataclass, field
from datetime import datetime

from marketplace.entidades.produto import Produto
from marketplace.utils import gerar_id


@dataclass
class Avaliacao:
    produto: Produto
    comprador_nome: str
    nota: int
    comentario: str
    id: str = field(default_factory=gerar_id)
    data: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        if not isinstance(self.produto, Produto):
            raise TypeError('Avaliacao deve conter um Produto.')
        if not self.comprador_nome or not self.comprador_nome.strip():
            raise ValueError('Nome do comprador nao pode ser vazio.')
        if not (1 <= self.nota <= 5):
            raise ValueError('Nota deve estar entre 1 e 5.')
        if not self.comentario or not self.comentario.strip():
            raise ValueError('Comentario nao pode ser vazio.')

    def __str__(self) -> str:
        return (
            f'Avaliacao [id={self.id}, produto={self.produto.nome}, '
            f'nota={self.nota}/5, comprador={self.comprador_nome}]'
        )
