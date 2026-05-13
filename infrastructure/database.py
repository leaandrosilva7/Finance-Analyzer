from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# pasta onde ESTE arquivo está
BASE_DIR = Path(__file__).resolve().parent

# banco sempre dentro de infrastructure/
DB_PATH = BASE_DIR / "finance.db"

print("DB PATH:", DB_PATH)  # debug (pode remover depois)

db = create_engine(f"sqlite:///{DB_PATH}")
# fábrica de sessões
Session = sessionmaker(bind=db) # bind=db -> usar esta conexão de banco para executar o comando

# classe base para modelos ORM
Base = declarative_base()

# OBS:
# ORM (Object Relational Mapping) permite manipular o banco usando objetos Python.
# O bind conecta as sessões ao banco definido no engine.
# Este arquivo apenas configura o acesso ao banco.

"""
Conexão com o banco de dados:

- create_engine: define como o Python se conecta ao banco.
- Session: fábrica de sessões (conversas temporárias com o banco).
- Cada Session aberta permite ler/escrever dados até o commit().
"""


import os
print("DB REAL PATH:", os.path.abspath("finance.db"))