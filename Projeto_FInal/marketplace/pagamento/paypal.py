from marketplace.pagamento.base import MetodoPagamento


class PagamentoPaypal(MetodoPagamento):
    def processar_pagamento(self, valor: float) -> bool:
        return True

    def nome(self) -> str:
        return 'PayPal'
