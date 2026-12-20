from src.database import get_connection

# Opções permitidas no sistema
PRIORITIES = ["Baixa", "Média", "Alta"]

STATUSES = [
    "A Fazer",
    "Em Progresso",
    "Concluído"
]

def create_task(title, description, priority):
    """Cadastra uma nova tarefa."""

    if not title or not title.strip():
        raise ValueError("O título da tarefa é obrigatório.")

    if priority not in PRIORITIES:
        raise ValueError("Prioridade inválida.")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, description, priority)
            VALUES (?, ?, ?)
            """,
            (title.strip(), description.strip(), priority)
        )

        return cursor.lastrowid

def get_all_tasks():
    """Lista todas as tarefas cadastradas."""

    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM tasks ORDER BY id DESC"
        ).fetchall()

def get_task(task_id):
    """Busca uma tarefa pelo seu identificador."""

    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

def update_task(task_id, title, description, priority, status):
    """Atualiza uma tarefa existente."""

    if not title or not title.strip():
        raise ValueError("O título é obrigatório.")

    if priority not in PRIORITIES:
        raise ValueError("Prioridade inválida.")

    if status not in STATUSES:
        raise ValueError("Status inválido.")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET title = ?,
                description = ?,
                priority = ?,
                status = ?
            WHERE id = ?
            """,
            (
                title.strip(),
                description.strip(),
                priority,
                status,
                task_id
            )
        )

        return cursor.rowcount > 0

def delete_task(task_id):
    """Exclui uma tarefa cadastrada."""

    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        return cursor.rowcount > 0

def get_productivity_report():
    """Gera indicadores de produtividade das tarefas."""

    with get_connection() as connection:
        total = connection.execute(
            "SELECT COUNT(*) FROM tasks"
        ).fetchone()[0]

        status_counts = connection.execute(
            """
            SELECT status, COUNT(*) AS quantidade
            FROM tasks
            GROUP BY status
            """
        ).fetchall()

        priority_counts = connection.execute(
            """
            SELECT priority, COUNT(*) AS quantidade
            FROM tasks
            GROUP BY priority
            """
        ).fetchall()

        return {
            "total": total,
            "status": {
                item["status"]: item["quantidade"]
                for item in status_counts
            },
            "prioridade": {
                item["priority"]: item["quantidade"]
                for item in priority_counts
            }
        }