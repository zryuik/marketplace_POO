# Marketplace POO

## Sobre o Projeto

Projeto desenvolvido em **Python** para a disciplina de **Programação Orientada a Objetos (POO)** do curso de **Análise e Desenvolvimento de Sistemas (ADS)**.

A aplicação simula um marketplace, permitindo o gerenciamento de vendedores, produtos, pedidos, avaliações e pagamentos. O projeto foi estruturado com foco em boas práticas de desenvolvimento e na aplicação dos princípios **SOLID**, visando um código organizado, extensível e de fácil manutenção.

---

## Funcionalidades

* Cadastro de vendedores;
* Cadastro e gerenciamento de produtos;
* Criação e controle de pedidos;
* Sistema de avaliações;
* Processamento de pagamentos;
* Suporte à adição de novos métodos de pagamento.

---

## Princípios SOLID Aplicados

### SRP — Single Responsibility Principle

O módulo de avaliações possui responsabilidade única, concentrando exclusivamente as regras relacionadas às avaliações.

### OCP — Open/Closed Principle

O sistema de pagamentos foi projetado para permitir a inclusão de novos métodos de pagamento sem necessidade de modificar o código existente.

### DIP — Dependency Inversion Principle

A camada de persistência depende de abstrações em vez de implementações concretas, reduzindo o acoplamento e facilitando futuras alterações.

---

## Tecnologias Utilizadas

* Python 3
* Programação Orientada a Objetos (POO)
* Princípios SOLID
* Git
* GitHub

---

## Conceitos Aplicados

* Encapsulamento
* Herança
* Polimorfismo
* Abstração
* Interfaces e abstrações
* Boas práticas de desenvolvimento
* Arquitetura orientada a objetos
