# marketplace_POO

Projeto de marketplace simples para praticar POO com entidades, servicos e repositorio em memoria. O fluxo principal cria vendedor, produto, pedido, processa pagamento e registra avaliacao.

## Estrutura

- Entradas e demo: [Projeto_FInal/main.py](Projeto_FInal/main.py) e [Projeto_FInal/menu.py](Projeto_FInal/menu.py)
- Facade do sistema: [Projeto_FInal/gerenciador.py](Projeto_FInal/gerenciador.py)
- Dominio e regras: [Projeto_FInal/marketplace/entidades](Projeto_FInal/marketplace/entidades)
- Casos de uso: [Projeto_FInal/marketplace/servicos](Projeto_FInal/marketplace/servicos)
- Persistencia em memoria: [Projeto_FInal/marketplace/repositorio](Projeto_FInal/marketplace/repositorio)
- Pagamentos (estrategias): [Projeto_FInal/marketplace/pagamento](Projeto_FInal/marketplace/pagamento)
- Utilidades (gerador de id): [Projeto_FInal/marketplace/utils.py](Projeto_FInal/marketplace/utils.py)

## Como funciona

- O menu cria dados de exemplo e chama o facade (gerenciador).
- O gerenciador coordena os servicos de vendedor, produto, pedido e avaliacao.
- Cada servico valida e salva entidades no repositorio em memoria.
- Pagamentos usam uma estrategia que implementa o contrato de metodo de pagamento.

## Como adicionar funcionalidade nova

### Exemplo: novo metodo de pagamento

1. Crie uma classe em [Projeto_FInal/marketplace/pagamento](Projeto_FInal/marketplace/pagamento) implementando o contrato de [Projeto_FInal/marketplace/pagamento/base.py](Projeto_FInal/marketplace/pagamento/base.py).
2. Use o novo metodo no fluxo do menu (ou no lugar que faz o pagamento).

```python
from marketplace.pagamento.base import MetodoPagamento


class PagamentoTransferencia(MetodoPagamento):
	def processar_pagamento(self, valor: float) -> bool:
		return True

	def nome(self) -> str:
		return 'Transferencia'
```

### Exemplo: nova entidade e servico

1. Crie a entidade em [Projeto_FInal/marketplace/entidades](Projeto_FInal/marketplace/entidades), validando campos no `__post_init__`.
2. Crie o servico em [Projeto_FInal/marketplace/servicos](Projeto_FInal/marketplace/servicos) usando o repositorio generico.
3. Exponha o servico no facade em [Projeto_FInal/gerenciador.py](Projeto_FInal/gerenciador.py).
4. Atualize o menu para demonstrar o novo fluxo.

## Como remover sem quebrar o projeto

- Mapeie dependencias: menu, gerenciador e servicos costumam ser o centro das chamadas.
- Remova primeiro os pontos de entrada (menu e main) que usam a funcionalidade.
- Depois remova o facade e o servico; por ultimo, remova a entidade e o repositorio.
- Ajuste imports e validacoes que referenciam a funcionalidade removida.
- Execute o fluxo principal para garantir que nao ha chamadas restantes.

## Dicas de manutencao

- Mantenha as validacoes de entidade consistentes com o dominio.
- Evite logica de negocio no menu; mantenha nos servicos.
- O repositorio em memoria pode ser trocado por outro sem alterar os servicos.