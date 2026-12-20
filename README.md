# TechFlow Solutions
## Sistema Web de Gestão Ágil de Tarefas

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Tests](https://img.shields.io/badge/Tests-Pytest-green)
![Quality](https://img.shields.io/badge/Code%20Quality-Ruff-purple)

## 1. Apresentação do projeto

O **TechFlow Solutions** é uma aplicação web desenvolvida para auxiliar equipes na organização, no acompanhamento e no gerenciamento de tarefas relacionadas a projetos.

A proposta é oferecer uma ferramenta simples e centralizada, permitindo que os integrantes acompanhem as atividades, identifiquem prioridades e visualizem o andamento das demandas.

O sistema foi desenvolvido como parte de um projeto acadêmico com foco na aplicação de conceitos de desenvolvimento de software, metodologias ágeis, controle de versão, testes automatizados e integração contínua.

## 2. Problema identificado

Em equipes que desenvolvem projetos, a falta de organização das atividades pode provocar atrasos, dificuldade de comunicação, perda de informações e falta de visibilidade sobre o andamento do trabalho.

O TechFlow busca reduzir esses problemas por meio de um ambiente que centraliza o registro e o acompanhamento das tarefas.

## 3. Objetivos

### Objetivo geral

Desenvolver uma aplicação web para gerenciamento de tarefas, aplicando boas práticas de desenvolvimento, organização ágil e controle de qualidade.

### Objetivos específicos

- Organizar as atividades de uma equipe.
- Permitir o acompanhamento das tarefas.
- Identificar prioridades e situações de execução.
- Aplicar conceitos de metodologias ágeis.
- Utilizar controle de versão com Git e GitHub.
- Implementar testes automatizados.
- Verificar a qualidade do código.
- Automatizar verificações por meio do GitHub Actions.
- Documentar as decisões e a evolução do projeto.

## 4. Escopo e funcionalidades

### Funcionalidades implementadas

- Cadastro de tarefas.
- Listagem das tarefas cadastradas.
- Edição de informações.
- Exclusão de tarefas.
- Definição de prioridades:
  - Baixa;
  - Média;
  - Alta.
- Controle de status:
  - A Fazer;
  - Em Progresso;
  - Concluído.
- Validação de campos obrigatórios.
- Armazenamento persistente utilizando SQLite.

### Evolução planejada

Será desenvolvido um módulo de relatório de produtividade da equipe, com indicadores sobre a distribuição e a situação das tarefas.

Essa funcionalidade será incorporada como uma mudança de escopo, com registro no quadro Kanban, implementação, testes e documentação da justificativa.

## 5. Tecnologias utilizadas

| Tecnologia | Aplicação no projeto |
|---|---|
| Python | Linguagem principal |
| Flask | Desenvolvimento da aplicação web |
| SQLite | Banco de dados |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização da interface |
| Pytest | Testes automatizados |
| Ruff | Análise estática e qualidade do código |
| python-dotenv | Carregamento de variáveis de ambiente |
| Git | Controle de versão |
| GitHub | Hospedagem do repositório |
| GitHub Projects | Gerenciamento das atividades |
| GitHub Actions | Integração contínua |

## 6. Arquitetura e organização

O projeto utiliza uma organização modular, separando as responsabilidades da aplicação.

- `app.py`: controla as rotas e a comunicação entre a interface e as operações do sistema.
- `models.py`: concentra as operações de cadastro, consulta, atualização e exclusão.
- `database.py`: gerencia a conexão e a inicialização do banco de dados.
- `templates/`: armazena as páginas HTML.
- `static/`: contém os arquivos de estilização.
- `tests/`: contém os testes automatizados.
- `.github/workflows/`: armazena a configuração da integração contínua.

### Estrutura de diretórios

```text
TechFlow-Solutions/
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── database.py
│   └── models.py
├── tests/
│   ├── __init__.py
│   └── test_tasks.py
├── templates/
│   ├── index.html
│   └── editar.html
├── static/
│   └── style.css
├── docs/
├── .github/
│   └── workflows/
│       └── tests.yml
├── .gitignore
├── .env
├── requirements.txt
└── README.md
```

**Observação:** o arquivo `.env` é utilizado localmente para armazenar configurações sensíveis e não deve ser enviado ao repositório. Ele é protegido pelo `.gitignore`.

## 7. Instalação e configuração

### 7.1. Requisitos

Para executar o projeto, é necessário possuir:

- Python 3.12 ou compatível.
- Git.
- Visual Studio Code ou outro editor.
- Navegador atualizado.

### 7.2. Clonar o repositório

```bash
git clone https://github.com/kennysonpachecosousa-lgtm/TechFlow-Solutions.git
```

### 7.3. Acessar a pasta

```bash
cd TechFlow-Solutions
```

### 7.4. Criar ambiente virtual

No Windows:

```powershell
python -m venv venv
```

Ativar o ambiente:

```powershell
.\venv\Scripts\Activate.ps1
```

### 7.5. Instalar dependências

```bash
python -m pip install -r requirements.txt
```

### 7.6. Configurar a chave secreta

O projeto utiliza uma variável de ambiente chamada `SECRET_KEY`, evitando manter uma chave fixa diretamente no código.

Crie um arquivo chamado `.env` na raiz do projeto, com o seguinte formato:

```env
SECRET_KEY=COLOQUE_SUA_CHAVE_ALEATORIA_AQUI
```

Gere uma chave segura com Python:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Copie o resultado e coloque no lugar indicado no arquivo `.env`.

**Importante:** não compartilhe sua chave e não envie o arquivo `.env` ao GitHub.

## 8. Como executar a aplicação

Com o ambiente virtual ativado e a configuração realizada, execute:

```bash
python -m src.app
```

A aplicação ficará disponível em:

http://127.0.0.1:5000

O banco de dados SQLite é inicializado automaticamente quando a aplicação é iniciada.

Para encerrar o servidor, utilize `Ctrl + C` no terminal.

## 9. Testes automatizados

O projeto utiliza Pytest para verificar o comportamento das principais operações do sistema.

Os testes contemplam:

1. Cadastro de tarefas.
2. Listagem de tarefas.
3. Atualização de tarefas.
4. Exclusão de tarefas.
5. Impedimento de cadastro com título vazio.
6. Validação de prioridades inválidas.

### Executar os testes

```bash
python -m pytest -v
```

Os testes utilizam um banco de dados temporário, evitando interferências nos dados utilizados pela aplicação.

A execução local realizada durante o desenvolvimento apresentou seis testes aprovados.

## 10. Qualidade do código

O Ruff é utilizado para realizar verificações estáticas no código Python, identificando problemas de organização e possíveis inconsistências.

Para executar:

```bash
python -m ruff check src tests
```

O resultado esperado é:

```text
All checks passed!
```

## 11. Integração contínua (CI)

O projeto utiliza GitHub Actions para automatizar verificações sempre que alterações são enviadas para a branch `main` ou quando são abertos pull requests direcionados a essa branch.

O fluxo executa as seguintes etapas:

1. Baixa o código do repositório.
2. Configura o ambiente Python.
3. Instala as dependências.
4. Executa a verificação de qualidade com Ruff.
5. Executa os testes automatizados com Pytest.

A integração contínua permite identificar problemas antes que alterações sejam incorporadas ao projeto.

O resultado de cada execução pode ser acompanhado na aba **Actions** do GitHub.

## 12. Metodologia ágil

O desenvolvimento utiliza uma abordagem baseada em Kanban.

As atividades são organizadas em três etapas:

- **To Do:** atividades pendentes.
- **In Progress:** atividades em desenvolvimento.
- **Done:** atividades concluídas.

O gerenciamento é realizado pelo GitHub Projects, permitindo acompanhar o andamento das atividades e organizar as prioridades.

As alterações do código são registradas por meio de commits, utilizando mensagens que identificam o tipo de mudança realizada.

## 13. Segurança da aplicação

Durante o desenvolvimento foram adotadas medidas para reduzir a exposição de informações sensíveis:

- Utilização de variável de ambiente para a `SECRET_KEY`.
- Armazenamento local das configurações no arquivo `.env`.
- Inclusão do `.env` no `.gitignore`.
- Exclusão de arquivos temporários e caches do controle de versão.
- Utilização de consultas SQL parametrizadas nas operações com o banco de dados.
- Desativação do modo de depuração na inicialização normal da aplicação.

Essas medidas ajudam a evitar a exposição de configurações e reduzem riscos comuns durante o desenvolvimento.

**Limitação:** a aplicação utiliza o servidor de desenvolvimento do Flask e não está configurada para implantação em ambiente de produção. Uma implantação real exige servidor WSGI adequado, configuração de ambiente e outras medidas de segurança.

## 14. Mudança de escopo

Durante o planejamento inicial, o sistema foi definido para realizar operações básicas de gerenciamento de tarefas.

Como evolução do projeto, foi identificada a possibilidade de acrescentar um relatório de produtividade da equipe.

A proposta é permitir uma visão consolidada das tarefas, facilitando a identificação de atividades concluídas, pendentes e em andamento.

A mudança será registrada no GitHub Projects e acompanhada de implementação, testes e atualização da documentação.

## 15. Documentação complementar

Os documentos técnicos, diagramas UML e demais evidências do desenvolvimento serão organizados no diretório `docs/`.

Essa documentação tem como finalidade registrar a arquitetura, os requisitos, as decisões técnicas e a evolução do sistema.

## 16. Considerações finais

O TechFlow Solutions permite aplicar, de maneira prática, conhecimentos relacionados ao desenvolvimento web, banco de dados, controle de versão, testes automatizados e metodologias ágeis.

Além da implementação das funcionalidades, o projeto busca demonstrar a importância da documentação, da segurança e da integração contínua durante o ciclo de desenvolvimento de software.

## 17. Repositório

**GitHub:**

https://github.com/kennysonpachecosousa-lgtm/TechFlow-Solutions