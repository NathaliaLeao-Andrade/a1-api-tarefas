# API de Tarefas com Flask

# Descrição

Este projeto foi desenvolvido para a atividade prática da disciplina **Programação para Web I** do curso de **Análise e Desenvolvimento de Sistemas**.

A aplicação consiste em uma API REST simples criada com Python e o framework Flask, responsável por realizar operações básicas de CRUD (Create, Read, Update e Delete) para gerenciamento de tarefas.

Os dados são armazenados em um arquivo JSON, funcionando como uma base de dados simples.

# Tecnologias utilizadas

* Python
* Flask
* JSON

## Estrutura do projeto

a1-api-tarefas/
├── app.py
├── tarefas.json
├── README.md
└── endpoints.md

## Como executar o projeto

# 1. Instalar o Flask

No terminal, execute:

python -m pip install flask

# 2. Executar a aplicação

python app.py

# 3. Acessar no navegador

http://127.0.0.1:5000/

## Rotas da API

# GET /

Verifica se a API está funcionando.

# GET /tarefas

Lista todas as tarefas cadastradas.

# GET /tarefas/{id}

Busca uma tarefa específica pelo ID.

# POST /tarefas

Cadastra uma nova tarefa.

Exemplo de JSON:

{
  "titulo": "Fazer atividade",
  "descricao": "Enviar no GitHub",
  "status": "pendente"
}

# PUT /tarefas/{id}

Atualiza uma tarefa existente.

Exemplo de JSON:

{
  "titulo": "Atividade atualizada",
  "descricao": "Já finalizei",
  "status": "concluida"
}

# DELETE /tarefas/{id}

Remove uma tarefa do sistema.

## Observações

* A aplicação não possui interface gráfica.
* O foco do projeto é o desenvolvimento do back-end.
* Todas as operações CRUD foram implementadas e testadas.

## Autor

Projeto desenvolvido por Nathália Leao Andrade
