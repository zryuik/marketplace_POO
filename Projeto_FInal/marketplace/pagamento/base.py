from abc import ABC, abstractmethod


class MetodoPagamento(ABC):

    @abstractmethod
    def processar_pagamento(self, valor: float) -> bool:
        raise NotImplementedError

    @abstractmethod
    def nome(self) -> str:
        raise NotImplementedError
