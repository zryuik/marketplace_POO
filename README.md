# Marketplace — Sistema de Marketplace em Python

Projeto acadêmico da disciplina **Programação Orientada a Objetos** que implementa um marketplace com foco nos **princípios SOLID**.


ESSE SCRIPT FOI CRIADO POR YURE SANTOS TODOS OS DIREITOS SAO RESERVADOS A ELE!!!



---

## Sumário

1. [Visão Geral](#1-visão-geral)
2. [Estrutura do Projeto](#2-estrutura-do-projeto)
3. [Explicação do Código — Passo a Passo](#3-explicação-do-código--passo-a-passo)
   - [3.1 main.py — Ponto de Entrada](#31-mainpy--ponto-de-entrada)
   - [3.2 gerenciador.py — Fachada (Facade)](#32-gerenciadorpy--fachada-facade)
   - [3.3 menu.py — Demonstração](#33-menupy--demonstração)
   - [3.4 marketplace/utils.py — Utilitários](#34-marketplaceutilspy--utilitários)
   - [3.5 Entidades — Camada de Domínio](#35-entidades--camada-de-domínio)
   - [3.6 Serviços — Regras de Negócio](#36-serviços--regras-de-negócio)
   - [3.7 Repositórios — Persistência](#37-repositórios--persistência)
   - [3.8 Pagamentos — Strategy Pattern](#38-pagamentos--strategy-pattern)
4. [SOLID na Prática](#4-solid-na-prática)
5. [Hierarquia de Chamadas](#5-hierarquia-de-chamadas)
6. [Como Executar](#6-como-executar)

---

## 1. Visão Geral

O sistema resolve o **Problema 9 — Sistema de Marketplace**, que pede o controle de:
- **Vendedores**
- **Produtos**
- **Pedidos**
- **Avaliações**
- **Pagamentos** (com suporte a novos meios futuramente)

A arquitetura separa o código em **4 camadas**: entidades (domínio), serviços (regras), repositórios (persistência) e pagamentos (estratégias). Um **Facade** centraliza a comunicação entre elas.

---

## 2. Estrutura do Projeto

```
Projeto_FInal/
├── main.py                    # Ponto de entrada
├── gerenciador.py             # Facade do sistema
├── menu.py                    # Demonstração no terminal
└── marketplace/
    ├── __init__.py             # (vazio)
    ├── utils.py                # Gerador de IDs
    ├── entidades/              # Classes de domínio
    │   ├── __init__.py
    │   ├── vendedor.py
    │   ├── produto.py
    │   ├── item_pedido.py
    │   ├── pedido.py
    │   └── avaliacao.py
    ├── servicos/               # Casos de uso
    │   ├── __init__.py
    │   ├── vendedor.py
    │   ├── produto.py
    │   ├── pedido.py
    │   └── avaliacao.py
    ├── repositorio/            # Persistência
    │   ├── __init__.py
    │   ├── base.py              # Abstração genérica
    │   └── memoria.py           # Implementação concreta
    └── pagamento/              # Estratégias de pagamento
        ├── __init__.py
        ├── base.py              # Classe abstrata
        ├── pix.py
        ├── boleto.py
        ├── cartao_credito.py
        └── paypal.py
```

---

## 3. Explicação do Código — Passo a Passo

---

### 3.1 main.py — Ponto de Entrada

**Arquivo:** `main.py` (12 linhas)

```python
from gerenciador import GerenciadorMarketplace
from menu import MenuInterativo

def main():
    gerenciador = GerenciadorMarketplace()
    menu = MenuInterativo(gerenciador)
    menu.exibir_menu_principal()

if __name__ == '__main__':
    main()
```

**O que acontece aqui:**

1. `GerenciadorMarketplace()` é instanciado — isso cria todos os repositórios e serviços internamente.
2. `MenuInterativo(gerenciador)` recebe o gerenciador como dependência (injeção de dependência manual).
3. `exibir_menu_principal()` executa uma demonstração sequencial completa.

O bloco `if __name__ == '__main__'` garante que o código só roda quando o arquivo é executado diretamente (não quando importado).

---

### 3.2 gerenciador.py — Fachada (Facade)

**Arquivo:** `gerenciador.py` (62 linhas)

```python
class GerenciadorMarketplace:
    def __init__(self):
        self.repositorio_vendedor = RepositorioEmMemoria()
        self.repositorio_produto = RepositorioEmMemoria()
        self.repositorio_pedido = RepositorioEmMemoria()
        self.repositorio_avaliacao = RepositorioEmMemoria()

        self.servico_vendedor = ServicoVendedor(self.repositorio_vendedor)
        self.servico_produto = ServicoProduto(self.repositorio_produto)
        self.servico_pedido = ServicoPedido(self.repositorio_pedido)
        self.servico_avaliacao = ServicoAvaliacao(self.repositorio_avaliacao)
```

**Por que isso é um Facade?** O padrão **Facade** fornece uma interface simplificada para um conjunto de subsistemas. Aqui, em vez de o menu precisar criar serviços e repositórios manualmente, ele só interage com `GerenciadorMarketplace`.

**Injeção de dependência:** Cada serviço recebe seu repositório via construtor. Isso permite trocar a implementação do repositório sem alterar o serviço.

Cada método público (ex: `criar_vendedor()`, `criar_produto()`, `processar_pagamento()`) delega para o serviço correspondente:

```python
def criar_vendedor(self, nome: str, email: str):
    return self.servico_vendedor.criar_vendedor(nome=nome, email=email)
```

---

### 3.3 menu.py — Demonstração

**Arquivo:** `menu.py` (75 linhas)

```python
class MenuInterativo:
    def __init__(self, gerenciador: GerenciadorMarketplace):
        self.gerenciador = gerenciador

    def exibir_menu_principal(self):
```

Executa um fluxo completo e sequencial com dados fixos de exemplo:

1. **Criar vendedor** — `Joao Silva`, `joao@email.com`
2. **Criar produto** — `Teclado Mecanico RGB`, R$ 249,90, associado ao vendedor
3. **Criar pedido** — 2 unidades do teclado, comprador `Maria Oliveira`
4. **Processar pagamento** — via `PagamentoPix()`
5. **Confirmar pedido** — status vai de `pendente` → `pago` → `confirmado`
6. **Registrar avaliação** — nota 5, comentário sobre o produto

Cada etapa imprime o resultado no terminal. O menu **não contém regras de negócio** — ele só chama o gerenciador e exibe resultados.

---

### 3.4 marketplace/utils.py — Utilitários

**Arquivo:** `marketplace/utils.py` (4 linhas)

```python
import uuid

def gerar_id() -> str:
    return str(uuid.uuid4())[:8]
```

Gera um ID único de 8 caracteres usando UUID4. Usado como `default_factory` nos `dataclass` das entidades, garantindo que cada nova instância tenha um ID único automaticamente.

---

### 3.5 Entidades — Camada de Domínio

Todas as entidades usam `@dataclass` do Python, que reduz o código boilerplate (construtor, `__repr__`, `__eq__`). A validação é feita no `__post_init__`, que o Python chama automaticamente após o `__init__`.

#### Vendedor (`entidades/vendedor.py`, 19 linhas)

```python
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
```

**Validações:** nome não vazio, email com `@`. Se falhar, a entidade nem é criada.

#### Produto (`entidades/produto.py`, 22 linhas)

```python
@dataclass
class Produto:
    nome: str
    preco: float
    vendedor: Vendedor
    id: str = field(default_factory=gerar_id)

    def __post_init__(self):
        if not self.nome.strip():
            raise ValueError('Nome do produto nao pode ser vazio.')
        if self.preco <= 0:
            raise ValueError('Preco do produto deve ser maior que zero.')
        if not isinstance(self.vendedor, Vendedor):
            raise TypeError('Produto deve ter um Vendedor associado (composicao).')
```

**Composição:** `Produto` contém um `Vendedor` — a validação `isinstance` garante que o objeto associado é do tipo correto.

#### ItemPedido (`entidades/item_pedido.py`, 20 linhas)

```python
@dataclass
class ItemPedido:
    produto: Produto
    quantidade: int

    @property
    def subtotal(self) -> float:
        return self.produto.preco * self.quantidade
```

**Property:** `subtotal` é calculado dinamicamente — não é armazenado, é derivado de `preco * quantidade`. Isso evita dados redundantes.

#### Pedido (`entidades/pedido.py`, 28 linhas)

```python
@dataclass
class Pedido:
    itens: List[ItemPedido]
    comprador_nome: str
    comprador_email: str
    status: str = 'pendente'       # padrão
    id: str = field(default_factory=gerar_id)

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self.itens)
```

**Status** começa como `'pendente'` e muda para `'pago'` → `'confirmado'`.  
**Total** é a soma dos subtotais dos itens (property, calculado em tempo real).

#### Avaliacao (`entidades/avaliacao.py`, 26 linhas)

```python
@dataclass
class Avaliacao:
    produto: Produto
    comprador_nome: str
    nota: int
    comentario: str
    id: str = field(default_factory=gerar_id)
    data: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        if not (1 <= self.nota <= 5):
            raise ValueError('Nota deve estar entre 1 e 5.')
```

**Validações:** nota entre 1 e 5, campos de texto não vazios. A `data` é gerada automaticamente com `datetime.now`.

---

### 3.6 Serviços — Regras de Negócio

Cada serviço recebe um `Repositorio` via construtor e opera sobre ele.

#### ServicoVendedor (`servicos/vendedor.py`, 22 linhas)

```python
class ServicoVendedor:
    def __init__(self, repositorio_vendedor: Repositorio):
        self._repositorio = repositorio_vendedor

    def criar_vendedor(self, nome: str, email: str) -> Vendedor:
        vendedor = Vendedor(nome=nome, email=email)
        self._repositorio.salvar(vendedor)
        return vendedor
```

1. Cria a entidade `Vendedor` (as validações do `__post_init__` rodam aqui)
2. Salva no repositório
3. Retorna a entidade criada

#### ServicoProduto (`servicos/produto.py`, 23 linhas)

Mesmo padrão de `ServicoVendedor`. Cria `Produto`, valida, salva, retorna.

#### ServicoPedido (`servicos/pedido.py`, 46 linhas)

É o serviço mais complexo, com três operações:

```python
def processar_pagamento(self, pedido_id: str, metodo: MetodoPagamento) -> bool:
    pedido = self._repositorio.buscar_por_id(pedido_id)
    if pedido is None:
        raise ValueError('Pedido nao encontrado.')
    if pedido.status != 'pendente':
        raise ValueError('Pedido ja foi processado.')

    sucesso = metodo.processar_pagamento(pedido.total)
    if sucesso:
        pedido.status = 'pago'
        self._repositorio.salvar(pedido)
    return sucesso
```

**Regras de negócio:**
- Só processa pedido que existe
- Só processa pedido com status `'pendente'`
- O método de pagamento é recebido como parâmetro (polimorfismo)
- Se o pagamento for aprovado, o status muda para `'pago'`

```python
def confirmar_pedido(self, pedido_id: str) -> Pedido:
    pedido = self._repositorio.buscar_por_id(pedido_id)
    if pedido is None:
        raise ValueError('Pedido nao encontrado.')
    if pedido.status != 'pago':
        raise ValueError('Pedido precisa ser pago antes de confirmar.')
    pedido.status = 'confirmado'
    self._repositorio.salvar(pedido)
    return pedido
```

Só confirma pedidos que estão `'pago'` — nunca antes.

#### ServicoAvaliacao (`servicos/avaliacao.py`, 23 linhas)

```python
class ServicoAvaliacao:
    def __init__(self, repositorio_avaliacao: Repositorio):
        self._repositorio = repositorio_avaliacao

    def criar_avaliacao(self, produto, comprador_nome, nota, comentario) -> Avaliacao:
        avaliacao = Avaliacao(produto, comprador_nome, nota, comentario)
        self._repositorio.salvar(avaliacao)
        return avaliacao

    def listar_avaliacoes_do_produto(self, produto_id: str):
        return [a for a in self._repositorio.listar_todos()
                if a.produto.id == produto_id]
```

Filtra avaliações por produto usando list comprehension.

---

### 3.7 Repositórios — Persistência

#### Repositorio (abstrato genérico) — `repositorio/base.py`

```python
from abc import ABC, abstractmethod
from typing import Generic, List, Optional, TypeVar

T = TypeVar('T')

class Repositorio(ABC, Generic[T]):
    @abstractmethod
    def salvar(self, entidade: T) -> None: ...

    @abstractmethod
    def buscar_por_id(self, id: str) -> Optional[T]: ...

    @abstractmethod
    def listar_todos(self) -> List[T]: ...

    @abstractmethod
    def remover(self, id: str) -> bool: ...
```

**Generic[T]** — o tipo genérico `T` permite que o repositório funcione com qualquer entidade (Vendedor, Produto, etc.) sem perder type safety.

**ABC + @abstractmethod** — define um contrato: qualquer implementação concreta precisa implementar todos os 4 métodos.

#### RepositorioEmMemoria — `repositorio/memoria.py`

```python
class RepositorioEmMemoria(Repositorio[T]):
    def __init__(self):
        self._dados: Dict[str, T] = {}

    def salvar(self, entidade: T) -> None:
        id_entidade = getattr(entidade, 'id', None)
        if id_entidade is None:
            raise AttributeError('Entidade nao possui atributo "id".')
        self._dados[str(id_entidade)] = entidade
```

Usa um dicionário `Dict[str, T]` para armazenar as entidades em memória. O método `salvar` usa `getattr` para pegar o atributo `id` da entidade dinamicamente.

**DIP na prática:** os serviços dependem de `Repositorio` (abstração), não de `RepositorioEmMemoria` (implementação). Se amanhã precisar de PostgreSQL, basta criar `RepositorioPostgreSQL(Repositorio[T])` e injetar nos serviços — o código dos serviços não muda.

---

### 3.8 Pagamentos — Strategy Pattern

#### MetodoPagamento (abstrato) — `pagamento/base.py`

```python
class MetodoPagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor: float) -> bool:
        raise NotImplementedError

    @abstractmethod
    def nome(self) -> str:
        raise NotImplementedError
```

Define o contrato que todo método de pagamento deve seguir.

#### Implementações concretas

Todas seguem o mesmo padrão simples:

```python
# pagamento/pix.py
class PagamentoPix(MetodoPagamento):
    def processar_pagamento(self, valor: float) -> bool:
        return True

    def nome(self) -> str:
        return 'PIX'
```

| Arquivo | Classe | `nome()` | `processar_pagamento()` |
|---------|--------|----------|------------------------|
| `pix.py` | `PagamentoPix` | "PIX" | `return True` |
| `boleto.py` | `PagamentoBoleto` | "Boleto" | `return True` |
| `cartao_credito.py` | `PagamentoCartaoCredito` | "Cartao de Credito" | `return True` |
| `paypal.py` | `PagamentoPaypal` | "PayPal" | `return True` |

**OCP na prática:** O sistema está **aberto para extensão** (novos métodos de pagamento podem ser adicionados criando novas classes) e **fechado para modificação** (nenhum código existente precisa ser alterado para adicionar um novo método).

Para adicionar `PagamentoTransferencia`, basta criar:

```python
class PagamentoTransferencia(MetodoPagamento):
    def processar_pagamento(self, valor: float) -> bool:
        return True

    def nome(self) -> str:
        return 'Transferencia'
```

---

## 4. SOLID na Prática

### SRP — Single Responsibility Principle
**Onde:** `ServicoAvaliacao` (`servicos/avaliacao.py`)

A classe cuida **apenas** de avaliações. Se precisar mudar regras de avaliação, só este arquivo é alterado. Não mistura regras de vendedor, produto ou pedido no mesmo lugar.

```
ServicoAvaliacao
  ├── criar_avaliacao()          ← só avaliação
  └── listar_avaliacoes_do_produto()  ← só avaliação
```

### OCP — Open/Closed Principle
**Onde:** `MetodoPagamento` e suas implementações (`pagamento/`)

| Situação | Aberto para | Fechado para |
|----------|-------------|--------------|
| Novo método | ✅ Criar classe nova | ❌ Modificar existentes |
| Exemplo | `PagamentoTransferencia()` | `base.py`, `pedido.py` |

```python
# Isto funciona sem modificar código existente:
pagamento = PagamentoTransferencia()
servico.processar_pagamento(pedido_id, pagamento)
```

### LSP — Liskov Substitution Principle
**Onde:** Todas as subclasses de `MetodoPagamento`

Qualquer método de pagamento pode substituir `MetodoPagamento` sem quebrar o sistema:

```python
def processar_pagamento(self, pedido_id, metodo: MetodoPagamento):
    # metodo pode ser Pix, Boleto, Cartao, PayPal — funciona igual
    return metodo.processar_pagamento(pedido.total)
```

### ISP — Interface Segregation Principle
**Onde:** `Repositorio` e `MetodoPagamento`

As interfaces são mínimas e coesas:

```
Repositorio          MetodoPagamento
  salvar()             processar_pagamento()
  buscar_por_id()      nome()
  listar_todos()
  remover()
```

Cada classe só implementa o que precisa. Ninguém é forçado a implementar métodos que não usa.

### DIP — Dependency Inversion Principle
**Onde:** `Repositorio` (abstração) + Serviços (dependem da abstração)

```
ANTES (acoplamento rígido):           DEPOIS (DIP aplicado):
Servico → RepositorioEmMemoria        Servico → Repositorio (abstrato)
                                                       ↙        ↘
                                          RepositorioEmMemoria  RepositorioPostgreSQL (futuro)
```

```python
# Antes de DIP — difícil trocar
class ServicoVendedor:
    def __init__(self):
        self._repositorio = RepositorioEmMemoria()

# Depois de DIP — fácil trocar
class ServicoVendedor:
    def __init__(self, repositorio: Repositorio):
        self._repositorio = repositorio
```

---

## 5. Hierarquia de Chamadas

```
main.py
  │
  └── GerenciadorMarketplace()
        ├── cria 4 RepositorioEmMemoria
        ├── cria 4 Servicos (cada um recebe seu repositório)
        │
        └── MenuInterativo(gerenciador)
              │
              ├── gerenciador.criar_vendedor()
              │     └── ServicoVendedor.criar_vendedor()
              │           ├── Vendedor.__post_init__()  ← valida
              │           └── Repositorio.salvar()
              │
              ├── gerenciador.criar_produto()
              │     └── ServicoProduto.criar_produto()
              │           ├── Produto.__post_init__()   ← valida
              │           └── Repositorio.salvar()
              │
              ├── gerenciador.criar_pedido()
              │     └── ServicoPedido.criar_pedido()
              │           ├── ItemPedido.__post_init__() ← valida
              │           ├── Pedido.__post_init__()     ← valida
              │           └── Repositorio.salvar()
              │
              ├── gerenciador.processar_pagamento()
              │     └── ServicoPedido.processar_pagamento()
              │           ├── busca pedido
              │           ├── valida status 'pendente'
              │           ├── metodo.processar_pagamento()  ← polimorfismo!
              │           └── status → 'pago'
              │
              ├── gerenciador.confirmar_pedido()
              │     └── ServicoPedido.confirmar_pedido()
              │           ├── valida status 'pago'
              │           └── status → 'confirmado'
              │
              └── gerenciador.criar_avaliacao()
                    └── ServicoAvaliacao.criar_avaliacao()
                          ├── Avaliacao.__post_init__()   ← valida
                          └── Repositorio.salvar()
```

Cada camada só se comunica com a camada imediatamente abaixo. O menu nunca acessa repositórios ou entidades diretamente — tudo passa pelo Facade.

---

## 6. Como Executar

```bash
# A partir do diretório Projeto_FInal
python main.py
```

A saída será:
```
=== SISTEMA MARKETPLACE (demo via MenuInterativo) ===

1. CRIANDO VENDEDOR...
   Vendedor [id=a1b2c3d4, nome=Joao Silva]
   Total de vendedores: 1

2. REGISTRANDO PRODUTO...
   Produto [id=e5f6g7h8, nome=Teclado Mecanico RGB, ...]

3. CRIANDO PEDIDO...

4. PROCESSANDO PAGAMENTO...
   Metodo escolhido: PIX
   Pagamento aprovado com sucesso!

5. CONFIRMANDO PEDIDO...

6. REGISTRANDO AVALIACAO...

=== DEMO FINALIZADA ===
```
