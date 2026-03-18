import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("vendas.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto TEXT,
    categoria TEXT,
    valor REAL,
    data DATE
)
""")

produtos = [
    ("Notebook", "Eletrônicos"),
    ("Celular", "Eletrônicos"),
    ("Camiseta", "Roupas"),
    ("Tênis", "Roupas"),
    ("Mouse", "Acessórios"),
    ("Teclado", "Acessórios")
]

for _ in range(500):
    produto, categoria = random.choice(produtos)
    valor = round(random.uniform(50, 5000), 2)
    data = datetime.now() - timedelta(days=random.randint(0, 365))

    cursor.execute("""
    INSERT INTO vendas (produto, categoria, valor, data)
    VALUES (?, ?, ?, ?)
    """, (produto, categoria, valor, data.strftime("%Y-%m-%d")))

conn.commit()
conn.close()

print("Banco criado e populado!")
