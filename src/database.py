
import sqlite3
from pathlib import Path

# Define o caminho do banco de dados
DATABASE = Path(__file__).resolve().parent.parent / "techflow.db"

def get_connection():
    """Estabelece uma conexão com o banco de dados."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    """Cria a tabela de tarefas caso ela ainda não exista."""
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                priority TEXT NOT NULL DEFAULT 'Média',
                status TEXT NOT NULL DEFAULT 'A Fazer',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    print("Banco de dados TechFlow inicializado com sucesso!")