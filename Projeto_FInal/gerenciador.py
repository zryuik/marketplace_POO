from marketplace.repositorio import RepositorioEmMemoria
from marketplace.servicos import (
    ServicoAvaliacao,
    ServicoPedido,
    ServicoProduto,
    ServicoVendedor,
)


class GerenciadorMarketplace:
    """Facade que agrupa serviços do marketplace (Pedido e Avaliação).

    Objetivo: oferecer uma API simples similar ao gerenciador do projeto
    `P.O.O - Notificador Com S.O.L.I.D` para ser usada pelo `menu`/`main`.
    """

    def __init__(self):
        self.repositorio_vendedor = RepositorioEmMemoria()
        self.repositorio_produto = RepositorioEmMemoria()
        self.repositorio_pedido = RepositorioEmMemoria()
        self.repositorio_avaliacao = RepositorioEmMemoria()

        self.servico_vendedor = ServicoVendedor(self.repositorio_vendedor)
        self.servico_produto = ServicoProduto(self.repositorio_produto)
        self.servico_pedido = ServicoPedido(self.repositorio_pedido)
        self.servico_avaliacao = ServicoAvaliacao(self.repositorio_avaliacao)

    def criar_vendedor(self, nome: str, email: str):
        return self.servico_vendedor.criar_vendedor(nome=nome, email=email)

    def listar_vendedores(self):
        return self.servico_vendedor.listar_vendedores()

    def criar_produto(self, nome: str, preco: float, vendedor):
        return self.servico_produto.criar_produto(
            nome=nome,
            preco=preco,
            vendedor=vendedor,
        )

    def listar_produtos(self):
        return self.servico_produto.listar_produtos()

    def criar_pedido(self, itens, comprador_nome: str, comprador_email: str):
        return self.servico_pedido.criar_pedido(
            itens=itens,
            comprador_nome=comprador_nome,
            comprador_email=comprador_email,
        )

    def processar_pagamento(self, pedido_id: str, metodo_pagamento):
        return self.servico_pedido.processar_pagamento(pedido_id, metodo_pagamento)

    def confirmar_pedido(self, pedido_id: str):
        return self.servico_pedido.confirmar_pedido(pedido_id)

    def criar_avaliacao(self, produto, comprador_nome: str, nota: int, comentario: str):
        return self.servico_avaliacao.criar_avaliacao(
            produto=produto,
            comprador_nome=comprador_nome,
            nota=nota,
            comentario=comentario,
        )

    def listar_avaliacoes(self, produto_id: str):
        return self.servico_avaliacao.listar_avaliacoes_do_produto(produto_id)
