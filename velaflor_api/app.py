from flask import Flask
from flask_cors import CORS
from produtos import buscar_produtos_db  # ajuste o nome do arquivo

app = Flask(__name__)
CORS(app)  # Permite requisições do Vue.js

@app.route('/api/produtos', methods=['GET'])
def get_produtos():
    return buscar_produtos_db()

if __name__ == '__main__':
    app.run(debug=True, port=5000)