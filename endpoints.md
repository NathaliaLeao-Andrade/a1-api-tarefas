# Documentação dos Endpoints da API

## GET /

Verifica se a API está funcionando.

Resposta:

```json
{
  "mensagem": "API de Tarefas funcionando com Flask!"
}
```

## GET /tarefas

Lista todas as tarefas cadastradas.

Exemplo de resposta:

```json
[
  {
    "descricao": "Finalizar atividade",
    "id": 1,
    "status": "pendente",
    "titulo": "Estudar Flask"
  },
  {
    "descricao": "Testando API",
    "id": 2,
    "status": "pendente",
    "titulo": "Minha tarefa"
  }
]
```

## GET /tarefas/{id}

Busca uma tarefa específica pelo ID.

Exemplo:

```bash
GET /tarefas/1
```
Resposta:

```json
{
  "descricao": "Finalizar atividade",
  "id": 1,
  "status": "pendente",
  "titulo": "Estudar Flask"
}
```

## POST /tarefas

Cadastra uma nova tarefa.

Exemplo de body:

```json
{
  "titulo": "Minha tarefa",
  "descricao": "Testando API",
  "status": "pendente"
}
```

Resposta:

```json
{
  "mensagem": "Tarefa cadastrada com sucesso!",
  "tarefa": {
    "id": 2,
    "titulo": "Minha tarefa",
    "descricao": "Testando API",
    "status": "pendente"
  }
}
```

## PUT /tarefas/{id}

Atualiza uma tarefa existente.

Exemplo:

```bash
PUT /tarefas/1
```

Body:

```json
{
  "titulo": "Tarefa atualizada",
  "descricao": "Agora foi",
  "status": "concluida"
}
```

Resposta:

```json
{
  "mensagem": "Tarefa atualizada com sucesso!",
  "tarefa": {
    "id": 1,
    "titulo": "Tarefa atualizada",
    "descricao": "Agora foi",
    "status": "concluida"
  }
}
```

## DELETE /tarefas/{id}

Remove uma tarefa do sistema.

Exemplo:

```bash
DELETE /tarefas/1
```

Resposta:

```json
{
  "mensagem": "Tarefa excluída com sucesso!"
}
```

