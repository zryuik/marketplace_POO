from dataclasses import dataclass, field

from marketplace.utils import gerar_id


@dataclass
class Vendedor:
    nome: str
    email: str
    id: str = field(default_factory=gerar_id)

    def __post_init__(self) -> None:
        if not self.nome or not self.nome.strip():
            raise ValueError('Nome do vendedor nao pode ser vazio.')
        if not self.email or '@' not in self.email:
            raise ValueError('Email do vendedor invalido.')

    def __str__(self) -> str:
        return f'Vendedor [id={self.id}, nome={self.nome}]'
