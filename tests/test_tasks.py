
import pytest

from src import database
from src.models import (
    create_task,
    get_all_tasks,
    get_task,
    update_task,
    delete_task
)

@pytest.fixture
def banco_teste(tmp_path, monkeypatch):
    """Cria um banco temporário para cada teste."""
    monkeypatch.setattr(
        database,
        "DATABASE",
        tmp_path / "test_techflow.db"
    )
    database.init_db()

def test_cadastrar_tarefa(banco_teste):
    task_id = create_task(
        "Organizar entregas",
        "Planejar entregas da semana",
        "Alta"
    )

    tarefa = get_task(task_id)

    assert tarefa is not None
    assert tarefa["title"] == "Organizar entregas"
    assert tarefa["priority"] == "Alta"

def test_listar_tarefas(banco_teste):
    create_task("Tarefa 1", "Descrição 1", "Baixa")
    create_task("Tarefa 2", "Descrição 2", "Média")

    tarefas = get_all_tasks()

    assert len(tarefas) == 2

def test_atualizar_tarefa(banco_teste):
    task_id = create_task("Tarefa antiga", "", "Baixa")

    resultado = update_task(
        task_id,
        "Tarefa atualizada",
        "Nova descrição",
        "Alta",
        "Em Progresso"
    )

    tarefa = get_task(task_id)

    assert resultado is True
    assert tarefa["title"] == "Tarefa atualizada"
    assert tarefa["status"] == "Em Progresso"

def test_excluir_tarefa(banco_teste):
    task_id = create_task("Tarefa para excluir", "", "Média")

    resultado = delete_task(task_id)

    assert resultado is True
    assert get_task(task_id) is None

def test_impedir_titulo_vazio(banco_teste):
    with pytest.raises(ValueError):
        create_task("", "Descrição", "Alta")

def test_impedir_prioridade_invalida(banco_teste):
    with pytest.raises(ValueError):
        create_task("Tarefa", "Descrição", "Urgente")
import pytest

from src import database
from src.models import (
    create_task,
    get_all_tasks,
    get_task,
    update_task,
    delete_task
)

@pytest.fixture
def banco_teste(tmp_path, monkeypatch):
    """Cria um banco temporário para cada teste."""
    monkeypatch.setattr(
        database,
        "DATABASE",
        tmp_path / "test_techflow.db"
    )
    database.init_db()

def test_cadastrar_tarefa(banco_teste):
    task_id = create_task(
        "Organizar entregas",
        "Planejar entregas da semana",
        "Alta"
    )

    tarefa = get_task(task_id)

    assert tarefa is not None
    assert tarefa["title"] == "Organizar entregas"
    assert tarefa["priority"] == "Alta"

def test_listar_tarefas(banco_teste):
    create_task("Tarefa 1", "Descrição 1", "Baixa")
    create_task("Tarefa 2", "Descrição 2", "Média")

    tarefas = get_all_tasks()

    assert len(tarefas) == 2

def test_atualizar_tarefa(banco_teste):
    task_id = create_task("Tarefa antiga", "", "Baixa")

    resultado = update_task(
        task_id,
        "Tarefa atualizada",
        "Nova descrição",
        "Alta",
        "Em Progresso"
    )

    tarefa = get_task(task_id)

    assert resultado is True
    assert tarefa["title"] == "Tarefa atualizada"
    assert tarefa["status"] == "Em Progresso"

def test_excluir_tarefa(banco_teste):
    task_id = create_task("Tarefa para excluir", "", "Média")

    resultado = delete_task(task_id)

    assert resultado is True
    assert get_task(task_id) is None

def test_impedir_titulo_vazio(banco_teste):
    with pytest.raises(ValueError):
        create_task("", "Descrição", "Alta")

def test_impedir_prioridade_invalida(banco_teste):
    with pytest.raises(ValueError):
        create_task("Tarefa", "Descrição", "Urgente")