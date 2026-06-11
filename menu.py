from marketplace.entidades import ItemPedido
from marketplace.pagamento.pix import PagamentoPix
from gerenciador import GerenciadorMarketplace


class MenuInterativo:
    def __init__(self, gerenciador: GerenciadorMarketplace):
        self.gerenciador = gerenciador

    def exibir_menu_principal(self):
        print('=== SISTEMA MARKETPLACE (demo via MenuInterativo) ===')
        print()

        print('1. CRIANDO VENDEDOR...')
        vendedor = self.gerenciador.criar_vendedor(
            nome='Joao Silva',
            email='joao@email.com',
        )
        print(f'   {vendedor}')
        print(f'   Total de vendedores: {len(self.gerenciador.listar_vendedores())}')
        print()

        print('2. REGISTRANDO PRODUTO...')
        produto = self.gerenciador.criar_produto(
            nome='Teclado Mecanico RGB',
            preco=249.90,
            vendedor=vendedor,
        )
        print(f'   {produto}')
        print(f'   Total de produtos: {len(self.gerenciador.listar_produtos())}')
        print()

        print('3. CRIANDO PEDIDO...')
        item = ItemPedido(produto=produto, quantidade=2)
        pedido = self.gerenciador.criar_pedido(
            itens=[item],
            comprador_nome='Maria Oliveira',
            comprador_email='maria@email.com',
        )
        print(f'   {pedido}')
        print(f'   Itens: {", ".join(str(i) for i in pedido.itens)}')
        print()

        print('4. PROCESSANDO PAGAMENTO...')
        metodo_pagamento = PagamentoPix()
        print(f'   Metodo escolhido: {metodo_pagamento.nome()}')
        print(f'   Valor: R${pedido.total:.2f}')

        sucesso = self.gerenciador.processar_pagamento(pedido.id, metodo_pagamento)
        if sucesso:
            print('   Pagamento aprovado com sucesso!')
        else:
            print('   Falha no pagamento.')
        print()

        print('5. CONFIRMANDO PEDIDO...')
        pedido_confirmado = self.gerenciador.confirmar_pedido(pedido.id)
        print(f'   {pedido_confirmado}')
        print()

        print('6. REGISTRANDO AVALIACAO...')
        avaliacao = self.gerenciador.criar_avaliacao(
            produto=produto,
            comprador_nome='Maria Oliveira',
            nota=5,
            comentario='Excelente teclado, muito confortavel para digitar!',
        )
        print(f'   {avaliacao}')
        print(f'   Comentario: "{avaliacao.comentario}"')

        avaliacoes = self.gerenciador.listar_avaliacoes(produto.id)
        print(f'   Total de avaliacoes para este produto: {len(avaliacoes)}')
        print()

        print('=== DEMO FINALIZADA ===')
