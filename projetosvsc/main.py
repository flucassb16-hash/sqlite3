import sqlite3

from dao.cliente_dao_2_3_4 import ClienteDao
from models.cliente import Cliente

# cria tabela
conn = sqlite3.connect("meu_banco.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS cliente (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    email TEXT
)
""")

conn.commit()
conn.close()

# resto do código
cliente = Cliente(1, "Ana", "ana@senai.br")

dao = ClienteDao()
dao.salvar(cliente)

clientes = dao.listar_todos()

for c in clientes:
    print(c.id, c.nome, c.email)