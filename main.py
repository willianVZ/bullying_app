from flask import Flask, request, jsonify
import logic  # importa suas funções

app = Flask(__name__)

# rota de cadastro
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    ra = data.get("ra")
    senha = data.get("senha")
    result = logic.registrar_user(ra, senha)
    return jsonify(result)

# rota de login
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    ra = data.get("ra")
    senha = data.get("senha")
    result = logic.login_user(ra, senha)
    return jsonify(result)

# rota para enviar denúncia
@app.route("/denuncia", methods=["POST"])
def denuncia():
    data = request.get_json()
    ra = data.get("ra")
    texto = data.get("texto")
    result = logic.adicionar_denuncia(ra, texto)
    return jsonify(result)

# rota para listar denúncias
@app.route("/denuncias", methods=["GET"])
def denuncias():
    result = logic.listar_denuncias()
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
