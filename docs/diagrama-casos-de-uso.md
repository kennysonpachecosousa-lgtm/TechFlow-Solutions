# Diagrama de Casos de Uso — TechFlow Solutions

## 1. Objetivo

Este diagrama representa as interações entre o usuário e o sistema TechFlow Solutions, demonstrando as funcionalidades disponíveis para o gerenciamento de tarefas.

## 2. Ator principal

**Usuário:** pessoa responsável por utilizar o sistema para organizar e acompanhar as tarefas de um projeto.

## 3. Casos de uso

- Cadastrar tarefa: registra uma nova tarefa com título, descrição e prioridade.
- Visualizar tarefas: apresenta as tarefas cadastradas.
- Editar tarefa: permite alterar os dados, a prioridade e o status.
- Excluir tarefa: remove uma tarefa cadastrada.
- Validar dados: verifica se os campos obrigatórios e os valores informados são válidos.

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
    end

    U --> C
    U --> V
    U --> E
    U --> X

    C -.->|inclui| D
    E -.->|inclui| D
```

## 5. Descrição dos relacionamentos

O usuário interage diretamente com as quatro funcionalidades principais do sistema.

As operações de cadastro e edição dependem da validação dos dados para impedir o registro de informações inválidas, como títulos vazios ou prioridades não permitidas.

## 6. Conclusão

A modelagem permite compreender as responsabilidades do usuário e os recursos oferecidos pelo sistema antes de avançar para outras etapas do desenvolvimento.
