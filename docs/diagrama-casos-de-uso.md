
# Diagrama de Casos de Uso — TechFlow Solutions

## 1. Objetivo

Este diagrama representa as interações entre o usuário e o sistema TechFlow Solutions, demonstrando as funcionalidades disponíveis para o gerenciamento e acompanhamento de tarefas.

## 2. Ator principal

**Usuário:** pessoa responsável por utilizar o sistema para organizar, acompanhar e gerenciar as tarefas de um projeto.

## 3. Casos de uso

- **Cadastrar tarefa:** registra uma nova tarefa com título, descrição e prioridade.
- **Visualizar tarefas:** apresenta as tarefas cadastradas.
- **Editar tarefa:** permite alterar os dados, a prioridade e o status de uma tarefa.
- **Excluir tarefa:** remove uma tarefa cadastrada.
- **Validar dados:** verifica se os campos obrigatórios e os valores informados são válidos.
- **Gerar relatório de produtividade:** apresenta o total de tarefas cadastradas e sua distribuição por status e prioridade.

## 4. Diagrama

```mermaid
flowchart LR
    U[Usuário]

    subgraph Sistema["TechFlow Solutions"]
        C((Cadastrar tarefa))
        V((Visualizar tarefas))
        E((Editar tarefa))
        X((Excluir tarefa))
        D((Validar dados))
        R((Gerar relatório de produtividade))
    end

    U --> C
    U --> V
    U --> E
    U --> X
    U --> R

    C -.->|inclui| D
    E -.->|inclui| D
```

## 5. Descrição dos relacionamentos

O usuário interage diretamente com as funcionalidades principais do sistema para cadastrar, visualizar, editar e excluir tarefas.

As operações de cadastro e edição dependem da validação dos dados para impedir o registro de informações inválidas, como títulos vazios ou prioridades não permitidas.

O usuário também pode acessar o relatório de produtividade para acompanhar a quantidade total de tarefas cadastradas e sua distribuição por status e prioridade.

## 6. Conclusão

A modelagem permite compreender as responsabilidades do usuário e os recursos oferecidos pelo TechFlow Solutions. O diagrama representa as funcionalidades principais do sistema, incluindo o gerenciamento de tarefas e o acompanhamento da produtividade, contribuindo para a compreensão do projeto e de seu desenvolvimento.
