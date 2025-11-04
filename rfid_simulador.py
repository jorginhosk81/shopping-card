import requests
import time
import random

# Simulação de produtos RFID
produtos = [
    {"nome": "Arroz", "preco": 1.49, "rfid": "RF001"},
    {"nome": "Massa", "preco": 0.99, "rfid": "RF002"},
    {"nome": "Leite", "preco": 0.89, "rfid": "RF003"},
    {"nome": "Café", "preco": 3.49, "rfid": "RF004"},
]

while True:
    produto = random.choice(produtos)
    print(f"[RFID] Produto lido: {produto['nome']}")
    try:
        requests.post("http://localhost:5000/add_produto", json=produto)
    except Exception as e:
        print("Erro:", e)
    time.sleep(5)
