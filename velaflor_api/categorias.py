from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import jsonify

def buscar_categorias_db():
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        "SELECT categoria_id, nome FROM categorias"
    )
    categorias = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(categorias)

