# Diagramas atualizados — AgendaEstética

Este documento reúne os diagramas da versão atual do AgendaEstética, elaborados a partir dos modelos e rotas presentes em `app.py`. Os diagramas podem ser visualizados diretamente no GitHub, que renderiza os blocos Mermaid.

## 1. Modelo Entidade-Relacionamento (MER)

O banco possui quatro entidades principais. Cada agendamento referencia um cliente, um profissional e um procedimento. Cada uma dessas entidades pode aparecer em vários agendamentos.

```mermaid
erDiagram
    CLIENTES ||--o{ AGENDAMENTOS : possui
    PROFISSIONAIS ||--o{ AGENDAMENTOS : atende
    PROCEDIMENTOS ||--o{ AGENDAMENTOS : classifica

    CLIENTES {
        int id PK
        string nome
        string telefone
        string email
    }

    PROFISSIONAIS {
        int id PK
        string nome
        string especialidade
        string telefone
        boolean ativo
    }

    PROCEDIMENTOS {
        int id PK
        string nome
        string descricao
        int duracao_minutos
        string horario_fixo
        float valor
        boolean ativo
    }

    AGENDAMENTOS {
        int id PK
        int cliente_id FK
        int profissional_id FK
        int procedimento_id FK
        string data
        string horario
        string status
        string observacoes
    }
```

**Regra importante:** não existe restrição de unicidade por profissional, data e horário. O sistema permite cadastrar agendamentos coincidentes ou sobrepostos, conforme a regra definida para o projeto.

## 2. Diagrama UML de caso de uso

O ator principal é o administrador, que utiliza a interface para manter os cadastros e organizar os agendamentos. A consulta do histórico do cliente está disponível por meio de uma rota da API.

```mermaid
flowchart LR
    ADM([Administrador])

    subgraph SISTEMA["Sistema Web AgendaEstética"]
        UC1([Gerenciar clientes])
        UC2([Gerenciar profissionais])
        UC3([Gerenciar procedimentos])
        UC4([Registrar agendamento])
        UC5([Consultar agenda])
        UC6([Editar agendamento])
        UC7([Concluir ou cancelar agendamento])
        UC8([Consultar histórico do cliente])
    end

    ADM --- UC1
    ADM --- UC2
    ADM --- UC3
    ADM --- UC4
    ADM --- UC5
    ADM --- UC6
    ADM --- UC7
    ADM --- UC8
```

## 3. Diagrama UML de sequência — criação de agendamento

O fluxo representa o envio dos dados pela interface, a validação no backend, a persistência no SQLite e o retorno da confirmação. As validações verificam os identificadores relacionados, a situação ativa dos registros aplicáveis e os formatos de data e horário.

```mermaid
sequenceDiagram
    actor Administrador
    participant Interface as Interface Web
    participant API as Flask API
    participant ORM as SQLAlchemy
    participant DB as Banco SQLite

    Administrador->>Interface: Preenche os dados do agendamento
    Interface->>API: POST /api/agendamentos (JSON)
    API->>API: Valida IDs e referências
    API->>API: Valida data e horário
    Note over API: Horários coincidentes são permitidos
    API->>ORM: Cria objeto Agendamento
    ORM->>DB: INSERT em agendamentos
    DB-->>ORM: Confirma gravação
    ORM-->>API: Retorna registro persistido
    API-->>Interface: HTTP 201 + JSON de sucesso
    Interface-->>Administrador: Exibe confirmação

    alt Dados inválidos ou referência inexistente
        API-->>Interface: HTTP 400 ou 404 + mensagem
        Interface-->>Administrador: Exibe mensagem de erro
    end
```

## 4. Correspondência com a implementação

| Elemento | Implementação |
|---|---|
| Cliente | Modelo `Cliente`, tabela `clientes` |
| Profissional | Modelo `Profissional`, tabela `profissionais` |
| Procedimento | Modelo `Procedimento`, tabela `procedimentos` |
| Agendamento | Modelo `Agendamento`, tabela `agendamentos` |
| Criação de agendamento | `POST /api/agendamentos` |
| Consulta da agenda | `GET /api/agendamentos` |
| Histórico do cliente | `GET /api/historico/<cliente_id>` |

**Observação:** os diagramas representam a estrutura e os fluxos identificados no código atual. A consulta de histórico está implementada como endpoint da API; não há, na interface atual, um botão específico de histórico.
