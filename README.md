# TechFlow Solutions
## Sistema Web de Gestão Ágil de Tarefas

O **TechFlow Solutions** é uma aplicação web desenvolvida para auxiliar no gerenciamento e acompanhamento de tarefas, permitindo organizar atividades, definir prioridades, controlar o andamento das demandas e visualizar indicadores de produtividade.

O projeto foi desenvolvido utilizando Python, Flask e SQLite, aplicando conceitos de desenvolvimento web, metodologia ágil, testes automatizados, controle de versão e boas práticas de segurança.

---

## 1. Apresentação do projeto

A organização de tarefas é essencial para o acompanhamento das atividades de uma equipe. A ausência de um controle centralizado pode dificultar a identificação de prioridades, o acompanhamento das entregas e a avaliação da produtividade.

O TechFlow Solutions foi desenvolvido como uma solução para centralizar essas informações em uma interface simples, permitindo o cadastro, a consulta, a edição e a exclusão de tarefas, além da visualização de relatórios.

## 2. Objetivos

### Objetivo geral

Desenvolver um sistema web de gerenciamento de tarefas que facilite a organização das atividades e o acompanhamento da produtividade.

### Objetivos específicos

- Implementar operações de cadastro, consulta, edição e exclusão de tarefas.
- Permitir a definição de prioridades.
- Controlar o status das atividades.
- Armazenar os dados em banco de dados SQLite.
- Disponibilizar relatórios de produtividade.
- Aplicar testes automatizados.
- Utilizar ferramentas de análise de qualidade de código.
- Organizar o desenvolvimento por meio de metodologia ágil.
- Documentar a arquitetura e o funcionamento do sistema.

## 3. Funcionalidades implementadas

### 3.1 Gerenciamento de tarefas

O sistema disponibiliza as seguintes operações:

- Cadastro de tarefas com título, descrição e prioridade.
- Listagem das tarefas cadastradas.
- Edição das informações e do status das tarefas.
- Exclusão de tarefas.
- Validação de informações obrigatórias.
- Organização das tarefas por prioridade e situação.

### 3.2 Priorização

As tarefas podem receber três níveis de prioridade:

- **Baixa**
- **Média**
- **Alta**

### 3.3 Controle de status

O andamento das tarefas é identificado por três situações:

- **A Fazer**
- **Em Progresso**
- **Concluído**

### 3.4 Relatório de produtividade

A aplicação possui uma área de relatórios acessível por meio do botão **Acessar relatórios**, localizado no painel principal.

O relatório apresenta:

- Total de tarefas cadastradas.
- Quantidade de tarefas por status.
- Quantidade de tarefas por prioridade.

Esses indicadores permitem visualizar a distribuição das atividades e acompanhar a situação geral das tarefas registradas.

## 4. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python 3.12 | Linguagem de programação |
| Flask | Framework web |
| SQLite | Banco de dados |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização da interface |
| Pytest | Testes automatizados |
| Ruff | Análise estática e qualidade do código |
| Git | Controle de versão |
| GitHub | Hospedagem do repositório |
| GitHub Actions | Integração contínua |
| GitHub Projects | Gerenciamento ágil das atividades |
| PlantUML | Modelagem dos diagramas UML |

## 5. Estrutura do projeto

```text
TechFlow-Solutions/
│
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── database.py
│   └── models.py
│
├── templates/
│   ├── index.html
│   ├── editar.html
│   └── relatorios.html
│
├── static/
│   └── style.css
│
├── tests/
│   └── test_tasks.py
│
├── docs/
│   ├── diagrama-casos-de-uso.md
│   ├── diagrama-casos-de-uso.puml
│   ├── diagrama-casos-de-uso.png.png
│   ├── diagrama-de-classes.puml
│   └── diagrama-de-classes.png
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── techflow.db
```

O arquivo `.env` contém configurações locais e não deve ser compartilhado no repositório público. O banco de dados SQLite é utilizado para armazenar as tarefas da aplicação.

## 6. Arquitetura da aplicação

A aplicação está organizada em camadas, separando as responsabilidades:

- **app.py:** responsável pelas rotas, requisições e integração entre a interface e as funções do sistema.
- **models.py:** contém as operações de gerenciamento das tarefas e a geração dos indicadores de produtividade.
- **database.py:** responsável pela inicialização e configuração do banco de dados.
- **templates:** contém as páginas HTML utilizadas na interface.
- **static:** armazena os arquivos de estilização CSS.
- **tests:** reúne os testes automatizados.
- **docs:** contém a documentação e os diagramas UML.

Essa organização facilita a manutenção, a compreensão e a evolução do código.

## 7. Instalação e configuração

### 7.1 Pré-requisitos

- Python 3.12 ou compatível.
- Git.
- Visual Studio Code ou outro editor de código.

### 7.2 Clonar o repositório

```bash
git clone https://github.com/kennysonpachecosousa-lgtm/TechFlow-Solutions.git
cd TechFlow-Solutions
```

### 7.3 Criar ambiente virtual

```bash
python -m venv venv
```

No Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 7.4 Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 7.5 Configurar a chave de segurança

Crie um arquivo `.env` na raiz do projeto e configure a variável:

```env
SECRET_KEY=SUA_CHAVE_ALEATORIA
```

Para gerar uma chave aleatória:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

A chave gerada deve ser utilizada no arquivo `.env`, sem ser publicada no GitHub.

## 8. Executar a aplicação

Com o ambiente virtual ativado e as dependências instaladas, execute:

```bash
python -m src.app
```

A aplicação estará disponível no navegador em:

```text
http://127.0.0.1:5000
```

O painel principal permite cadastrar, visualizar, editar e excluir tarefas, além de acessar os relatórios de produtividade.

## 9. Testes automatizados

Os testes foram desenvolvidos utilizando o framework Pytest, verificando o funcionamento das principais operações do sistema.

A suíte contempla oito cenários:

1. Cadastro de tarefas.
2. Listagem de tarefas.
3. Atualização de tarefas.
4. Exclusão de tarefas.
5. Validação de título vazio.
6. Validação de prioridade inválida.
7. Geração do relatório de produtividade.
8. Relatório sem tarefas cadastradas.

Para executar os testes:

```bash
python -m pytest -v
```

Na execução local validada durante o desenvolvimento, os oito testes foram aprovados.

## 10. Qualidade do código

Foi utilizada a ferramenta Ruff para realizar análise estática e identificar possíveis problemas de padronização e qualidade no código.

Comando utilizado:

```bash
python -m ruff check src tests
```

A execução validada apresentou o resultado:

```text
All checks passed!
```

## 11. Integração contínua com GitHub Actions

O projeto utiliza GitHub Actions para automatizar verificações a cada execução do fluxo de trabalho configurado no repositório.

O arquivo de configuração está localizado em:

```text
.github/workflows/tests.yml
```

O fluxo automatizado contempla:

1. Preparação do ambiente Python.
2. Instalação das dependências.
3. Análise estática com Ruff.
4. Execução dos testes automatizados com Pytest.

A integração contínua contribui para a identificação de falhas e para a manutenção da qualidade do projeto.

## 12. Metodologia ágil

O desenvolvimento foi organizado utilizando a metodologia Kanban, por meio do GitHub Projects.

O quadro foi estruturado nas seguintes colunas:

- **To Do:** atividades a realizar.
- **In Progress:** atividades em desenvolvimento.
- **Done:** atividades concluídas.

O gerenciamento visual permitiu acompanhar as demandas, organizar as prioridades e registrar o andamento das atividades durante o desenvolvimento.

## 13. Modelagem UML

Foram elaborados diagramas UML para representar a estrutura e o comportamento do sistema.

### Diagrama de casos de uso

Representa as interações do usuário com as funcionalidades disponíveis, incluindo o gerenciamento de tarefas e a geração de relatórios de produtividade.

Arquivo-fonte:

`docs/diagrama-casos-de-uso.puml`

### Diagrama de classes

Representa a organização das principais classes e responsabilidades da aplicação, demonstrando a relação entre a aplicação web e as operações de gerenciamento das tarefas.

Arquivo-fonte:

`docs/diagrama-de-classes.puml`

As imagens e os arquivos-fonte dos diagramas estão armazenados no diretório `docs`.

## 14. Segurança da aplicação

Foram adotadas medidas de segurança durante o desenvolvimento:

- Utilização de variável de ambiente para armazenar a `SECRET_KEY`.
- Exclusão do arquivo `.env` do controle de versão por meio do `.gitignore`.
- Utilização de consultas parametrizadas no acesso ao banco de dados.
- Desativação do modo de depuração na execução da aplicação.
- Separação das configurações e da lógica de negócio.

Essas medidas ajudam a reduzir a exposição de informações sensíveis e a evitar problemas comuns no desenvolvimento de aplicações web.

**Observação:** a aplicação foi desenvolvida para fins acadêmicos e de demonstração. Para utilização em produção, são necessários servidor WSGI apropriado, configuração de ambiente, controle de acesso e demais medidas de implantação segura.

## 15. Alteração de escopo e evolução funcional

Durante o desenvolvimento, o escopo funcional foi ampliado com a inclusão do módulo de relatório de produtividade.

A funcionalidade passou a apresentar indicadores relacionados ao total de tarefas cadastradas, à distribuição por status e à distribuição por prioridade.

A alteração foi incorporada à aplicação, integrada à estrutura do projeto e disponibilizada por meio de um botão de acesso no painel principal.

## 16. Considerações finais

O desenvolvimento do TechFlow Solutions permitiu aplicar conhecimentos de programação Python, desenvolvimento web, banco de dados, testes automatizados, controle de versão, integração contínua, modelagem UML e metodologia ágil.

A aplicação reúne funcionalidades de gerenciamento de tarefas e acompanhamento de produtividade em uma interface centralizada.

O projeto também demonstra a importância da organização do código, da documentação técnica, da validação automatizada e da utilização de ferramentas de desenvolvimento colaborativo.

## 17. Repositório

O código-fonte e o histórico de desenvolvimento estão disponíveis publicamente no GitHub:

[TechFlow Solutions — Repositório GitHub](https://github.com/kennysonpachecosousa-lgtm/TechFlow-Solutions)

**Projeto acadêmico — TechFlow Solutions**  
Sistema Web de Gestão Ágil de Tarefas.