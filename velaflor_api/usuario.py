import hashlib
from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import jsonify

def logar_usuario(email, senha):
    con = conectar()
    cursor = con.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        "SELECT email, senha FROM usuarios WHERE email = %s",
        (email,)
    )
    usuario = cursor.fetchone()
    cursor.close()
    con.close()

    if not usuario:
        return {'logado': False}

    senha_md5 = hashlib.md5(senha.encode()).hexdigest()

    if senha_md5 == usuario['senha']:
        return {'logado': True}
    else:
        return {'logado': False}

def criar_usuario_db(nome, email, telefone, senha, endereco):
    con = conectar()
    cursor = con.cursor()
    senha_md5 = hashlib.md5(senha.encode()).hexdigest()
    cursor.execute(
        "INSERT INTO usuarios (nome, email, telefone, senha, endereco) VALUES (%s, %s, %s, %s, %s)",
        (nome, email, telefone, senha_md5, endereco)
    )
    con.commit()
    cursor.close()
    con.close()

def buscar_usuarios_db():
    con = conectar()
    cursor = con.cursor(cursor_factory=RealDictCursor)
    cursor.execute("SELECT usuario_id, nome, email, telefone, endereco FROM usuarios")
    usuarios = cursor.fetchall()
    cursor.close()
    con.close()
    return jsonify(usuarios)