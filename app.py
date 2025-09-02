from flask import Flask, jsonify, request

app = Flask(__name__)

# Banco de dados em memória (só enquanto o servidor roda)
tarefas = [
    {"id": 1, "titulo": "Estudar Flask", "feito": False},
    {"id": 2, "titulo": "Fazer atividade de ADS", "feito": True}
]

# Listar todas as tarefas
@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    return jsonify(tarefas)

# Buscar tarefa por ID
@app.route("/tarefas/<int:id>", methods=["GET"])
def buscar_tarefa(id):
    tarefa = next((t for t in tarefas if t["id"] == id), None)
    return jsonify(tarefa) if tarefa else (jsonify({"erro": "Tarefa não encontrada"}), 404)

# Criar nova tarefa
@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    nova = request.json
    nova["id"] = len(tarefas) + 1
    tarefas.append(nova)
    return jsonify(nova), 201

# Atualizar tarefa
@app.route("/tarefas/<int:id>", methods=["PUT"])
def atualizar_tarefa(id):
    tarefa = next((t for t in tarefas if t["id"] == id), None)
    if not tarefa:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    dados = request.json
    tarefa.update(dados)
    return jsonify(tarefa)

# Deletar tarefa
@app.route("/tarefas/<int:id>", methods=["DELETE"])
def deletar_tarefa(id):
    global tarefas
    tarefas = [t for t in tarefas if t["id"] != id]
    return jsonify({"mensagem": "Tarefa deletada"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

