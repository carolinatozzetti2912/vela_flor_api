from flask import Flask, request
from flask_cors import CORS

from produtos import buscar_produtos_db, excluir_produto_db, criar_produto_db, atualizar_produto_db
from categorias import buscar_categorias_db
from usuario import logar_usuario, criar_usuario_db, buscar_usuarios_db

app = Flask(__name__)
CORS(app)

@app.route('/api')
def index():
    return 'API Loja de Eletrônicos rodando'

# ========== ROTAS DE LOGIN E USUÁRIOS ==========
@app.route('/api/login', methods=['POST'])
def login():
    dados = request.get_json()
    email = dados.get('email')
    senha = dados.get('senha')
    logado = logar_usuario(email, senha)
    return logado

@app.route('/api/usuarios', methods=['POST'])
def criar_usuario():
    usuario = request.get_json()
    nome = usuario.get('nome')
    email = usuario.get('email')
    telefone = usuario.get('telefone')
    senha = usuario.get('senha')
    endereco = usuario.get('endereco')

    criar_usuario_db(nome, email, telefone, senha, endereco)

    return {
        'msg': 'Usuário cadastrado com sucesso!'
    }

@app.route('/api/usuarios')
def get_usuario():
    lista_usuarios = buscar_usuarios_db()
    return lista_usuarios

# ========== ROTAS DE CATEGORIAS ==========
@app.route('/api/categorias')
def get_categorias():
    lista_categorias = buscar_categorias_db()
    return lista_categorias

# ========== ROTAS DE PRODUTOS ==========
@app.route('/api/produtos')
def get_produtos():
    lista_produtos = buscar_produtos_db()
    return lista_produtos

@app.route('/api/produtos/<int:produto_id>', methods=['DELETE'])
def excluir_produto(produto_id):
    excluir_produto_db(produto_id)
    return {
        'msg': 'Produto excluído com sucesso'
    }

@app.route('/api/produtos', methods=['POST'])
def criar_produto():
    produto = request.get_json()
    nome = produto.get('nome')
    descricao = produto.get('descricao')
    preco = produto.get('preco')
    marca = produto.get('marca')
    categoria_id = produto.get('categoria_id')

    criar_produto_db(nome, descricao, preco, marca, categoria_id)

    return {
        'msg': 'Produto cadastrado com sucesso!'
    }

@app.route('/api/produtos/<int:produto_id>', methods=['PUT'])
def atualizar_produto(produto_id):
    produto = request.get_json()
    nome = produto.get('nome')
    descricao = produto.get('descricao')
    preco = produto.get('preco')
    marca = produto.get('marca')
    categoria_id = produto.get('categoria_id')

    atualizar_produto_db(nome, descricao, preco, marca, categoria_id, produto_id)

    return {
        'msg': 'Produto atualizado com sucesso'
    }



if __name__ == '__main__':
    app.run(debug=True)
