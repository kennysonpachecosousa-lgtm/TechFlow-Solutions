# TechFlow Solutions
## Sistema Web de Gestão Ágil de Tarefas

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Tests](https://img.shields.io/badge/Tests-Pytest-green)
![Quality](https://img.shields.io/badge/Code%20Quality-Ruff-purple)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-success)

## 1. Apresentação do projeto

O **TechFlow Solutions** é uma aplicação web desenvolvida para auxiliar equipes na organização, no acompanhamento e no gerenciamento de tarefas relacionadas a projetos.

A ferramenta permite cadastrar, visualizar, editar e excluir tarefas, acompanhar prioridades e controlar o andamento das atividades.

O projeto foi desenvolvido como parte de uma atividade acadêmica, aplicando conceitos de desenvolvimento de software, metodologia ágil, controle de versão, testes automatizados, segurança e integração contínua.

## 2. Problema identificado

Em equipes que desenvolvem projetos, a falta de organização das atividades pode provocar atrasos, dificuldade de comunicação, perda de informações e falta de visibilidade sobre o andamento do trabalho.

O TechFlow busca reduzir esses problemas por meio de um ambiente centralizado para registrar e acompanhar tarefas.

## 3. Objetivos

### Objetivo geral

Desenvolver uma aplicação web para gerenciamento de tarefas, aplicando boas práticas de desenvolvimento, organização ágil e controle de qualidade.

### Objetivos específicos

- Organizar as atividades de uma equipe.
- Permitir o acompanhamento das tarefas.
- Identificar prioridades e situações de execução.
- Aplicar conceitos de metodologia ágil.
- Utilizar Git e GitHub para controle de versão.
- Implementar testes automatizados.
- Verificar a qualidade do código.
- Automatizar verificações com GitHub Actions.
- Documentar as decisões e a evolução do projeto.

## 4. Escopo e funcionalidades

O sistema disponibiliza as seguintes funcionalidades:

- Cadastro de tarefas.
- Listagem das tarefas cadastradas.
- Edição de informações.
- Exclusão de tarefas.
- Definição de prioridades: Baixa, Média e Alta.
- Controle de status: A Fazer, Em Progresso e Concluído.
- Validação de campos obrigatórios.
- Armazenamento persistente utilizando SQLite.
- Relatório de produtividade da equipe.

### Relatório de produtividade

Como evolução do escopo inicial, foi implementado um módulo de relatório de produtividade.

A funcionalidade permite visualizar informações consolidadas sobre as tarefas, auxiliando no acompanhamento da distribuição e da situação das atividades.

## 5. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Flask | Desenvolvimento da aplicação web |
| SQLite | Banco de dados |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização da interface |
| Pytest | Testes automatizados |
| Ruff | Qualidade e análise estática |
| python-dotenv | Gerenciamento de variáveis de ambiente |
| Git | Controle de versão |
| GitHub | Hospedagem do repositório |
| GitHub Projects | Gerenciamento das atividades |
| GitHub Actions | Integração contínua |

## 6. Arquitetura e organização

O projeto utiliza uma organização modular, separando as responsabilidades da aplicação.

- `src/app.py`: controla as rotas e a comunicação entre a interface e as operações do sistema.
- `src/models.py`: concentra as operações de gerenciamento das tarefas e os dados do relatório.
- `src/database.py`: gerencia a conexão e a inicialização do banco de dados.
- `templates/`: armazena as páginas HTML.
- `static/`: contém os arquivos de estilização.
- `tests/`: contém os testes automatizados.
- `docs/`: armazena a documentação e os diagramas UML.
- `.github/workflows/`: armazena a configuração da integração contínua.

## 7. Instalação e configuração

### 7.1. Requisitos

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

```powershell
python -m venv venv
```

### 7.5. Ativar ambiente virtual

No Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 7.6. Instalar dependências

```bash
python -m pip install -r requirements.txt
```

### 7.7. Configurar a chave secreta

O projeto utiliza uma variável de ambiente chamada `SECRET_KEY`.

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=SUA_CHAVE_ALEATORIA
```

Para gerar uma chave aleatória:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Não compartilhe sua chave secreta e não envie o arquivo `.env` ao GitHub.

## 8. Como executar a aplicação

Com o ambiente virtual ativado e as dependências instaladas, execute:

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
7. Teste do relatório de produtividade.
8. Teste do relatório quando não existem tarefas.

### Executar os testes

```bash
python -m pytest -v
```

A última execução local apresentada durante o desenvolvimento registrou oito testes aprovados.

Os testes utilizam um banco de dados temporário, evitando interferências nos dados utilizados pela aplicação.

## 10. Qualidade do código

O Ruff é utilizado para realizar verificações estáticas no código Python, identificando problemas de organização e possíveis inconsistências.

Para executar:

```bash
python -m ruff check src tests
```

Resultado esperado:

```text
All checks passed!
```

## 11. Integração contínua (CI)

O projeto utiliza GitHub Actions para automatizar verificações quando alterações são enviadas para a branch `main` ou quando são abertos pull requests direcionados a essa branch.

O fluxo executa as seguintes etapas:

1. Baixa o código do repositório.
2. Configura o ambiente Python.
3. Instala as dependências.
4. Executa a verificação de qualidade com Ruff.
5. Executa os testes automatizados com Pytest.

A integração contínua permite identificar problemas antes que alterações sejam incorporadas ao projeto.

Os resultados podem ser acompanhados na aba **Actions** do GitHub.

## 12. Metodologia ágil

O desenvolvimento utiliza uma abordagem baseada em Kanban.

As atividades são organizadas em três colunas:

- **To Do:** atividades pendentes.
- **In Progress:** atividades em desenvolvimento.
- **Done:** atividades concluídas.

O gerenciamento é realizado pelo GitHub Projects, permitindo acompanhar o andamento das atividades e organizar prioridades.

O histórico de desenvolvimento é registrado por meio de commits, utilizando mensagens que identificam o tipo de alteração realizada.

## 13. Segurança da aplicação

Durante o desenvolvimento foram adotadas medidas para reduzir a exposição de informações sensíveis:

- Utilização de variável de ambiente para a `SECRET_KEY`.
- Armazenamento local das configurações no arquivo `.env`.
- Inclusão do `.env` no `.gitignore`.
- Exclusão de arquivos temporários e caches do controle de versão.
- Utilização de consultas SQL parametrizadas nas operações com o banco de dados.
- Desativação do modo de depuração na inicialização normal da aplicação.

Essas medidas ajudam a reduzir riscos comuns durante o desenvolvimento.

**Limitação:** a aplicação utiliza o servidor de desenvolvimento do Flask e não está configurada para implantação em ambiente de produção.

## 14. Mudança de escopo

Durante o planejamento inicial, o sistema foi definido para realizar operações básicas de gerenciamento de tarefas.

Ao longo do desenvolvimento, foi identificada a necessidade de oferecer uma visão consolidada da produtividade da equipe.

Por esse motivo, o escopo foi ampliado com a implementação do módulo de relatório de produtividade.

A mudança foi incorporada ao projeto, registrada no histórico de desenvolvimento e acompanhada de testes automatizados.

Essa evolução demonstra a possibilidade de adaptar o planejamento às necessidades identificadas durante o desenvolvimento.

## 15. Diagramas UML

Foram elaborados dois diagramas para representar a estrutura e as funcionalidades do sistema.

### Diagrama de casos de uso

Representa as interações entre o usuário e as funcionalidades disponíveis no TechFlow Solutions.

Arquivo: `docs/diagrama-casos-de-uso.puml`

### Diagrama de classes

Representa os principais elementos da aplicação, seus atributos, métodos e relacionamentos.

Arquivo: `docs/diagrama-de-classes.puml`

As imagens e os arquivos-fonte dos diagramas estão disponíveis no diretório `docs/`.

## 16. Considerações finais

O TechFlow Solutions permitiu aplicar, de maneira prática, conhecimentos relacionados ao desenvolvimento web, banco de dados, controle de versão, testes automatizados, segurança e metodologias ágeis.

Além da implementação das funcionalidades, o projeto demonstra a importância da documentação, da qualidade do código e da integração contínua durante o ciclo de desenvolvimento de software.

## 17. Repositório

**GitHub:**

https://github.com/kennysonpachecosousa-lgtm/TechFlow-Solutions