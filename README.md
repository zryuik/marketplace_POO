# Marketplace POO

## Sobre o Projeto

Este projeto foi desenvolvido em **Python** como trabalho acadêmico da disciplina de **Programação Orientada a Objetos (POO)**, no **3º período do curso de Análise e Desenvolvimento de Sistemas (ADS)**.

O sistema simula um marketplace, permitindo o gerenciamento de vendedores, produtos, pedidos, avaliações e pagamentos, seguindo boas práticas de desenvolvimento de software e os princípios **SOLID**.

---

## Objetivo

Desenvolver uma aplicação orientada a objetos capaz de representar as operações básicas de um marketplace, com foco em organização, manutenção, escalabilidade e reutilização de código.

---

## Funcionalidades

* Cadastro de vendedores;
* Cadastro e gerenciamento de produtos;
* Criação e controle de pedidos;
* Sistema de avaliações;
* Processamento de pagamentos;
* Estrutura preparada para inclusão de novos meios de pagamento.

---

## Arquitetura e Princípios SOLID

O projeto foi desenvolvido aplicando conceitos fundamentais da Programação Orientada a Objetos e os princípios SOLID.

### ▶ SRP — Single Responsibility Principle

O módulo de avaliações possui responsabilidade única, sendo responsável exclusivamente pela lógica relacionada às avaliações dos produtos e vendedores.

### ▶ OCP — Open/Closed Principle

O sistema de pagamentos foi projetado para permitir a inclusão de novos métodos de pagamento sem alterar o código já existente.

Exemplos de métodos suportados ou facilmente extensíveis:

* Cartão de Crédito
* PIX
* Boleto
* Novos métodos futuros

### ▶ DIP — Dependency Inversion Principle

A camada de persistência depende de abstrações em vez de implementações concretas, reduzindo o acoplamento entre os componentes do sistema e facilitando futuras mudanças na forma de armazenamento dos dados.

---

## Tecnologias Utilizadas

* Python 3
* Programação Orientada a Objetos (POO)
* Princípios SOLID
* Git
* GitHub

---

## Estrutura do Sistema

O marketplace controla os seguintes elementos:

* [Usuários] Vendedores
* [Produtos] Produtos
* [Pedidos] Pedidos
* [Avaliações] Avaliações
* [Pagamentos] Pagamentos

---

## Contexto Acadêmico

### Problema 9 — Sistema de Marketplace

Um marketplace deseja controlar:

* Vendedores
* Produtos
* Pedidos
* Avaliações
* Pagamentos

Além disso, o sistema deve aceitar novos meios de pagamento futuramente, mantendo uma arquitetura extensível e de baixo acoplamento através da aplicação dos princípios SOLID.

---

## Objetivos de Aprendizagem

Este projeto teve como foco a aplicação prática de:

* Encapsulamento
* Herança
* Polimorfismo
* Abstração
* Interfaces e abstrações
* Boas práticas de desenvolvimento
* Princípios SOLID

---
