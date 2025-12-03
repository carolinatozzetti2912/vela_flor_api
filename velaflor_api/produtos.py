from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import Flask, jsonify, request

app = Flask(__name__)


# Buscar todas as velas
@app.route("/velas", methods=["GET"])
def buscar_velas():
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        """
        SELECT 
            v.vela_id,
            v.nome,
            v.descricao,
            v.preco,
            v.marca,
            c.nome AS categoria
        FROM 
            velas AS v
        JOIN categorias AS c
        ON c.categoria_id = v.categoria_id
        """
    )
    velas = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(velas)


# Buscar vela específica
@app.route("/velas/<int:vela_id>", methods=["GET"])
def buscar_vela(vela_id):
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        """
        SELECT 
            v.vela_id,
            v.nome,
            v.descricao,
            v.preco,
            v.marca,
            c.nome AS categoria
        FROM 
            velas AS v
        JOIN categorias AS c
        ON c.categoria_id = v.categoria_id
        WHERE v.vela_id = %s
        """,
        (vela_id,)
    )
    vela = cursor.fetchone()
    cursor.close()
    conn.close()
    if vela:
        return jsonify(vela)
    return jsonify({"error": "Vela não encontrada"}), 404


# Criar nova vela
@app.route("/velas", methods=["POST"])
def criar_vela():
    dados = request.json
    nome = dados.get("nome")
    descricao = dados.get("descricao")
    preco = dados.get("preco")
    marca = dados.get("marca")
    categoria_id = dados.get("categoria_id")

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO velas (nome, descricao, preco, marca, categoria_id)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING vela_id
        """,
        (nome, descricao, preco, marca, categoria_id)
    )
    conn.commit()
    vela_id = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return jsonify({"vela_id": vela_id, "mensagem": "Vela criada"}), 201


# Atualizar vela
@app.route("/velas/<int:vela_id>", methods=["PUT"])
def atualizar_vela(vela_id):
    dados = request.json
    nome = dados.get("nome")
    descricao = dados.get("descricao")
    preco = dados.get("preco")
    marca = dados.get("marca")
    categoria_id = dados.get("categoria_id")

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE velas
        SET nome=%s, descricao=%s, preco=%s, marca=%s, categoria_id=%s
        WHERE vela_id=%s
        """,
        (nome, descricao, preco, marca, categoria_id, vela_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensagem": "Vela atualizada"})


# Excluir vela
@app.route("/velas/<int:vela_id>", methods=["DELETE"])
def excluir_vela(vela_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM velas WHERE vela_id=%s", (vela_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensagem": "Vela excluída"})


if __name__ == "__main__":
    app.run(debug=True)
