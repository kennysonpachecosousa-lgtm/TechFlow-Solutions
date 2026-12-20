import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

from src.database import init_db
from src.models import (
    PRIORITIES,
    STATUSES,
    create_task,
    delete_task,
    get_all_tasks,
    get_productivity_report,
    get_task,
    update_task,
)

load_dotenv()
# Configuração principal da aplicação
app = Flask(__name__, template_folder="../templates", static_folder="../static")

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("A variável SECRET_KEY não foi configurada.")
# Inicialização do banco de dados
init_db()

@app.route("/")
def index():
    """Exibe o painel principal."""
    tasks = get_all_tasks()

    return render_template(
        "index.html",
        tasks=tasks,
        priorities=PRIORITIES,
        statuses=STATUSES
    )
@app.route("/relatorios")
def relatorios():
    """Exibe o relatório de produtividade da equipe."""
    report = get_productivity_report()

    return render_template(
        "relatorios.html",
        report=report
    )
@app.route("/criar", methods=["POST"])
def criar():
    """Cadastra uma nova tarefa."""

    title = request.form.get("title", "")
    description = request.form.get("description", "")
    priority = request.form.get("priority", "Média")

    try:
        create_task(title, description, priority)
        flash("Tarefa cadastrada com sucesso!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("index"))

@app.route("/editar/<int:task_id>", methods=["GET", "POST"])
def editar(task_id):
    """Consulta e atualiza uma tarefa."""

    task = get_task(task_id)

    if task is None:
        flash("Tarefa não encontrada.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":

        title = request.form.get("title", "")
        description = request.form.get("description", "")
        priority = request.form.get("priority", "")
        status = request.form.get("status", "")

        try:
            update_task(
                task_id,
                title,
                description,
                priority,
                status
            )

            flash("Tarefa atualizada com sucesso!", "success")
            return redirect(url_for("index"))

        except ValueError as error:
            flash(str(error), "error")

    return render_template(
        "editar.html",
        task=task,
        priorities=PRIORITIES,
        statuses=STATUSES
    )

@app.route("/excluir/<int:task_id>", methods=["POST"])
def excluir(task_id):
    """Exclui uma tarefa."""

    if delete_task(task_id):
        flash("Tarefa excluída com sucesso!", "success")
    else:
        flash("Tarefa não encontrada.", "error")

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=False)