from dataclasses import asdict
from typing import Dict, List, Optional, TypeVar

from supabase import Client

from marketplace.repositorio.base import Repositorio

T = TypeVar('T')


class RepositorioSupabase(Repositorio[T]):

    def __init__(self, tabela: str, client: Client):
        self._tabela = tabela
        self._client = client

    def salvar(self, entidade: T) -> None:
        dados = asdict(entidade)
        if 'data' in dados:
            dados['data'] = dados['data'].isoformat()
        self._client.table(self._tabela).insert(dados).execute()

    def buscar_por_id(self, id: str) -> Optional[T]:
        resposta = self._client.table(self._tabela).select('*').eq('id', id).execute()
        dados = resposta.data
        return dados[0] if dados else None

    def listar_todos(self) -> List[T]:
        resposta = self._client.table(self._tabela).select('*').execute()
        return resposta.data or []

    def remover(self, id: str) -> bool:
        resposta = self._client.table(self._tabela).delete().eq('id', id).execute()
        return len(resposta.data) > 0

    def buscar_por(self, **kwargs) -> List[T]:
        query = self._client.table(self._tabela).select('*')
        for coluna, valor in kwargs.items():
            query = query.eq(coluna, valor)
        resposta = query.execute()
        return resposta.data or []
