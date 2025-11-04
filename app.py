from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def get_db_connection():
    conn = sqlite3.connect('smartcart.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    conn = get_db_connection()
    produtos = conn.execute('SELECT * FROM produtos').fetchall()
    conn.close()
    return jsonify([dict(p) for p in produtos])

@app.route('/add_produto', methods=['POST'])
def adicionar_produto():
    data = request.json
    nome = data.get('nome')
    preco = data.get('preco')
    rfid = data.get('rfid')
    conn = get_db_connection()
    conn.execute('INSERT INTO produtos (nome, preco, rfid) VALUES (?, ?, ?)', (nome, preco, rfid))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Produto adicionado com sucesso!'})

if __name__ == '__main__':
    conn = get_db_connection()
    conn.execute('CREATE TABLE IF NOT EXISTS produtos (id INTEGER PRIMARY KEY, nome TEXT, preco REAL, rfid TEXT)')
    conn.close()
    app.run(host='0.0.0.0', port=5000)
