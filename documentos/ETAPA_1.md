# Etapa 1 – Planejamento do projeto

## 1. Identificação do projeto

**Nome:** AgendaEstética – Sistema Web de Agendamento e Gestão de Atendimentos para Clínicas de Estética  
**Instituição:** UCEFF  
**Curso:** Análise e Desenvolvimento de Sistemas  
**Aluno:** Paulo Henrique Rigo  
**Professor:** Caio Vinicio Koch dos Santos  

Esta etapa corresponde ao planejamento inicial do AgendaEstética, uma aplicação web proposta para auxiliar a organização dos atendimentos de uma clínica de estética.

## 2. Definição do problema e do escopo

O sistema foi planejado para reunir em um único ambiente as informações de clientes, profissionais, procedimentos e agendamentos, reduzindo a dependência de anotações e planilhas separadas.

A solução foi delimitada inicialmente para a rotina administrativa de uma única clínica. O administrador seria o responsável por manter os cadastros, registrar os atendimentos e consultar, alterar ou cancelar horários.

### 2.1 Funcionalidades previstas

- **RF01 – Clientes:** cadastrar, consultar, editar e excluir clientes.
- **RF02 – Profissionais:** cadastrar, consultar, editar e excluir profissionais.
- **RF03 – Procedimentos:** cadastrar, consultar, editar e excluir procedimentos.
- **RF04 – Agendamentos:** registrar agendamentos vinculando cliente, profissional e procedimento.
- **RF05 – Consulta da agenda:** consultar os horários por data e profissional.
- **RF06 – Alteração:** alterar a data, o horário ou os dados de um agendamento.
- **RF07 – Cancelamento:** cancelar agendamentos, mantendo o registro e o status.
- **RF08 – Validações:** validar campos obrigatórios e, conforme o planejamento inicial, impedir conflito de horário para o mesmo profissional.

O requisito RF08 representa a definição registrada no planejamento inicial. Requisitos e regras podem ser revistos durante a evolução do projeto.

### 2.2 Itens fora do escopo inicial

Não foram previstos para esta versão: controle financeiro, emissão de notas fiscais, gestão de estoque, prontuário clínico, prescrição, integração com sistemas externos, envio automático de mensagens, pagamentos on-line ou portal para o próprio cliente realizar agendamentos.

### 2.3 Requisitos não funcionais iniciais

A aplicação deveria funcionar em navegadores modernos, apresentar interface responsiva, armazenar os dados inicialmente em SQLite, organizar o código em módulos e validar os campos de entrada. O projeto também seria versionado no GitHub para registrar as alterações e permitir o acompanhamento do desenvolvimento.

## 3. Tecnologias e ferramentas escolhidas

| Tecnologia ou ferramenta | Finalidade planejada |
|---|---|
| Python | Linguagem principal para a lógica do sistema. |
| Flask | Framework web para implementar o backend, as rotas e as regras da aplicação. |
| HTML5, CSS3 e JavaScript | Estrutura, apresentação e interações das telas. |
| Bootstrap 5 | Apoio à construção de uma interface responsiva. |
| SQLite | Banco de dados para o armazenamento inicial. |
| SQLAlchemy | Mapeamento das entidades e interação com o banco de dados. |
| Git e GitHub | Controle de versão, armazenamento do repositório e acompanhamento das alterações. |
| Visual Studio Code | Editor utilizado para escrever e organizar o código-fonte. |
| diagrams.net (Draw.io) | Elaboração dos diagramas UML e do modelo entidade-relacionamento. |
| Figma | Ferramenta prevista para a criação dos wireframes das telas. |
| Plataforma Virtual UCEFF | Envio dos arquivos solicitados em cada entrega. |

A escolha dessas tecnologias considerou a disponibilidade de ferramentas acessíveis e de documentação. O Flask foi selecionado para manter o backend adequado ao porte do projeto; o SQLite, para facilitar a configuração inicial do banco; e o Bootstrap, para auxiliar na adaptação das telas a diferentes tamanhos de tela.

## 4. Planejamento e organização

O trabalho foi organizado em quatro fases:

1. **Iniciação e planejamento:** definir o problema e o escopo, identificar funcionalidades, escolher tecnologias, elaborar diagramas iniciais, organizar o cronograma, criar o repositório e compartilhar o acesso com o professor.
2. **Execução:** preparar o ambiente de desenvolvimento, criar a estrutura do sistema e implementar banco de dados, telas, cadastros, agendamentos e funcionalidades previstas.
3. **Monitoramento e controle:** acompanhar o cronograma, registrar alterações no GitHub, testar funcionalidades, identificar tarefas concluídas e pendentes e corrigir problemas.
4. **Encerramento:** realizar testes finais, revisar documentação e diagramas, organizar capturas de tela, preparar o código-fonte e os arquivos de entrega e apresentar a aplicação.

O desenvolvimento foi planejado para ser individual, com as tarefas organizadas por semana. Ao final de cada etapa, os arquivos produzidos seriam atualizados no GitHub para permitir o acompanhamento pelo professor.

## 5. Diagramas iniciais

Os diagramas do planejamento representam a primeira proposta da solução e poderiam ser ajustados conforme os requisitos fossem detalhados durante o desenvolvimento.

### 5.1 Diagrama UML de caso de uso

O ator principal definido foi o **administrador**, responsável por gerenciar clientes, profissionais e procedimentos, registrar agendamentos, consultar a agenda e alterar ou cancelar agendamentos.

### 5.2 Diagrama UML de sequência

O fluxo planejado para o registro de um agendamento começa com o administrador preenchendo os dados na tela web. A aplicação recebe a solicitação, valida as informações, consulta o banco de dados para verificar a disponibilidade, grava o agendamento e retorna uma confirmação à tela.

### 5.3 Modelo entidade-relacionamento (MER)

O modelo inicial foi composto por quatro entidades:

- **Cliente:** dados de identificação e contato do cliente.
- **Profissional:** dados do profissional e sua especialidade.
- **Procedimento:** nome, descrição, duração e preço.
- **Agendamento:** registro relacionado a um cliente, um profissional e um procedimento, com informações de data, horário, status e observações.

No modelo proposto, cada agendamento está associado a um cliente, a um profissional e a um procedimento. Cada uma dessas entidades pode estar relacionada a vários agendamentos.

Os diagramas foram definidos como versões iniciais de planejamento. O modelo físico do banco de dados e os scripts DDL/DML seriam desenvolvidos na etapa de funcionalidades básicas.

## 6. Cronograma inicial

O planejamento foi distribuído em oito semanas, com períodos estimados que poderiam ser ajustados de acordo com os prazos definidos pelo professor e com o andamento do desenvolvimento.

| Período | Atividades previstas | Resultado esperado |
|---|---|---|
| Semana 1 | Definir escopo e requisitos; escolher plataforma e tecnologias; criar repositório GitHub e convidar o professor. | Planejamento inicial e repositório criado. |
| Semana 2 | Revisar diagramas UML e MER; detalhar entidades e relacionamentos; planejar o banco de dados. | Diagramas e modelo de dados revisados. |
| Semana 3 | Preparar o ambiente; criar a estrutura Flask; configurar SQLite e SQLAlchemy. | Aplicação inicial executando e banco conectado. |
| Semana 4 | Implementar scripts iniciais do banco e cadastros de clientes e profissionais. | Banco inicial e cadastros básicos. |
| Semana 5 | Implementar cadastro de procedimentos e telas/wireframes; iniciar registro de agendamentos. | Telas iniciais e agendamentos em desenvolvimento. |
| Semana 6 | Implementar consulta da agenda, edição e cancelamento de agendamentos. | Funcionalidades centrais disponíveis. |
| Semana 7 | Implementar validações e prevenção de conflitos; testar fluxos e ajustar a interface. | Sistema revisado e principais erros corrigidos. |
| Semana 8 | Realizar testes finais; revisar documentação e diagramas; organizar capturas de tela e apresentação. | Aplicação final e materiais de entrega organizados. |

O andamento seria verificado ao final de cada semana. As tarefas concluídas seriam registradas no repositório, e as atividades pendentes poderiam ser reprogramadas quando necessário.

## 7. Organização do repositório e entregas

Foi definido o repositório GitHub **agenda-estetica** para armazenar o planejamento, os diagramas e os documentos do projeto, além dos arquivos de desenvolvimento.

**Repositório:** https://github.com/paulohenrique997/agenda-estetica

A estrutura inicialmente planejada previa arquivos de documentação, código da aplicação, rotas, modelos, templates, arquivos estáticos, testes, dependências e configurações.

### 7.1 Relação com as próximas entregas

- **Entrega 1 – Planejamento:** escopo, plataforma, tecnologias, diagramas iniciais, cronograma e repositório compartilhado.
- **Entrega 2 – Funcionalidades básicas:** scripts iniciais DDL/DML, parâmetros de conexão quando aplicável, wireframes e mecanismos iniciais de backend para receber requisições, tratar dados, consultar ou persistir informações e retornar respostas ao usuário.
- **Entrega 3 – Funcionalidades complementares:** avançar o desenvolvimento, revisar o planejamento, identificar pendências e implementar o que faltar.
- **Entrega 4 – Entrega final:** aplicação funcional, código-fonte, capturas de tela, MER, diagramas UML e documento de apresentação do projeto.

## 8. Considerações finais da etapa

O planejamento inicial estabeleceu a finalidade do AgendaEstética, delimitou as funcionalidades previstas e definiu as tecnologias, ferramentas, diagramas e atividades que orientariam o desenvolvimento. Também organizou a evolução do projeto em etapas, permitindo acompanhar as tarefas e registrar as mudanças no GitHub.

As definições apresentadas nesta etapa correspondem à proposta inicial e poderiam ser refinadas durante a implementação, conforme as orientações do professor e as necessidades identificadas ao longo do projeto.

---

**Fonte:** Documento *Planejamento e início do projeto – AgendaEstética*, UCEFF, novembro de 2026.
