from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

ARQUIVO_JSON = "tarefas.json"


def ler_tarefas():
    if not os.path.exists(ARQUIVO_JSON):
        with open(ARQUIVO_JSON, "w", encoding="utf-8") as arquivo:
            json.dump([], arquivo, ensure_ascii=False, indent=4)

    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if not conteudo:
                return []

            return json.loads(conteudo)

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def salvar_tarefas(tarefas):
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=4)


@app.route("/")
def inicio():
    return jsonify({"mensagem": "API de Tarefas funcionando com Flask!"})


# CREATE - cadastrar nova tarefa
@app.route("/tarefas", methods=["POST"])
def cadastrar_tarefa():
    tarefas = ler_tarefas()
    nova_tarefa = request.get_json()

    if not nova_tarefa:
        return jsonify({"erro": "Nenhum dado foi enviado."}), 400

    campos_obrigatorios = ["titulo", "descricao", "status"]
    for campo in campos_obrigatorios:
        if campo not in nova_tarefa:
            return jsonify({"erro": f"O campo '{campo}' é obrigatório."}), 400

    novo_id = 1
    if tarefas:
        novo_id = max(tarefa["id"] for tarefa in tarefas) + 1

    tarefa = {
        "id": novo_id,
        "titulo": nova_tarefa["titulo"],
        "descricao": nova_tarefa["descricao"],
        "status": nova_tarefa["status"]
    }

    tarefas.append(tarefa)
    salvar_tarefas(tarefas)

    return jsonify({
        "mensagem": "Tarefa cadastrada com sucesso!",
        "tarefa": tarefa
    }), 201


# READ - listar todas as tarefas
@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    tarefas = ler_tarefas()
    return jsonify(tarefas), 200


# READ - buscar tarefa por id
@app.route("/tarefas/<int:id>", methods=["GET"])
def buscar_tarefa(id):
    tarefas = ler_tarefas()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            return jsonify(tarefa), 200

    return jsonify({"erro": "Tarefa não encontrada."}), 404


# UPDATE - atualizar tarefa
@app.route("/tarefas/<int:id>", methods=["PUT"])
def atualizar_tarefa(id):
    tarefas = ler_tarefas()
    dados_atualizados = request.get_json()

    if not dados_atualizados:
        return jsonify({"erro": "Nenhum dado foi enviado."}), 400

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["titulo"] = dados_atualizados.get("titulo", tarefa["titulo"])
            tarefa["descricao"] = dados_atualizados.get("descricao", tarefa["descricao"])
            tarefa["status"] = dados_atualizados.get("status", tarefa["status"])

            salvar_tarefas(tarefas)

            return jsonify({
                "mensagem": "Tarefa atualizada com sucesso!",
                "tarefa": tarefa
            }), 200

    return jsonify({"erro": "Tarefa não encontrada."}), 404


# DELETE - excluir tarefa
@app.route("/tarefas/<int:id>", methods=["DELETE"])
def excluir_tarefa(id):
    tarefas = ler_tarefas()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefas.remove(tarefa)
            salvar_tarefas(tarefas)

            return jsonify({
                "mensagem": "Tarefa excluída com sucesso!"
            }), 200

    return jsonify({"erro": "Tarefa não encontrada."}), 404


if __name__ == "__main__":
    app.run(debug=True)