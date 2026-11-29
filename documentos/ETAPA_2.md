# Etapa 2 – Implementação das funcionalidades básicas

## 1. Objetivo da etapa

A segunda etapa do AgendaEstética corresponde ao início da implementação da solução planejada. Os arquivos do projeto registram a criação da estrutura inicial da aplicação web, a definição do banco de dados, os primeiros mecanismos de backend, a interface de apresentação e os recursos para testar as requisições da API.

Esta documentação foi reconstruída com base nos arquivos técnicos atualmente disponíveis no repositório GitHub. Por isso, descreve os componentes que estão documentados no projeto, sem atribuir datas ou atividades específicas que não estejam registradas nos arquivos.

## 2. Ambiente e tecnologias utilizadas

A implementação utiliza Python como linguagem principal e Flask para disponibilizar a aplicação web e suas rotas. O Flask-SQLAlchemy foi utilizado para mapear as entidades e facilitar a comunicação com o banco de dados SQLite.

As dependências registradas em `requirements.txt` são:

- Flask 3.1.1;
- Flask-SQLAlchemy 3.1.1.

A aplicação pode ser executada localmente, por meio do arquivo `app.py`. A página inicial é apresentada pelo navegador, enquanto os recursos de dados são disponibilizados por rotas da API.

## 3. Estrutura inicial do banco de dados

O arquivo `schema.sql` apresenta a estrutura relacional do sistema, organizada em quatro tabelas principais:

### 3.1 Tabela clientes

Armazena os dados dos clientes, com os campos:

- `id`: identificador do cliente;
- `nome`: nome do cliente, obrigatório;
- `telefone`: telefone, obrigatório;
- `email`: e-mail, com restrição de unicidade quando informado.

### 3.2 Tabela profissionais

Armazena os dados dos profissionais:

- `id`: identificador;
- `nome`: nome do profissional, obrigatório;
- `especialidade`: especialidade;
- `telefone`: telefone;
- `ativo`: indicador de situação do cadastro.

### 3.3 Tabela procedimentos

Armazena as informações dos procedimentos oferecidos:

- `id`: identificador;
- `nome`: nome do procedimento, obrigatório;
- `descricao`: descrição;
- `duracao_minutos`: duração em minutos;
- `horario_fixo`: horário sugerido, quando aplicável;
- `valor`: valor do procedimento;
- `ativo`: indicador de situação do cadastro.

### 3.4 Tabela agendamentos

Registra os atendimentos e relaciona as demais tabelas:

- `id`: identificador do agendamento;
- `cliente_id`: referência ao cliente;
- `profissional_id`: referência ao profissional;
- `procedimento_id`: referência ao procedimento;
- `data`: data do atendimento;
- `horario`: horário do atendimento;
- `status`: situação do agendamento, inicialmente definida como “Agendado”;
- `observacoes`: informações adicionais.

As chaves estrangeiras relacionam cada agendamento a um cliente, um profissional e um procedimento. O script também ativa a verificação de chaves estrangeiras no SQLite.

**Observação sobre a evolução do banco:** a versão do arquivo `schema.sql` presente no repositório contém uma restrição de unicidade para a combinação de profissional, data e horário. O código posterior de `app.py` possui uma rotina de migração para remover essa restrição de bancos antigos. Essa alteração acompanha a decisão posterior do projeto de permitir horários sobrepostos. Portanto, a restrição do script representa uma definição anterior, não a regra atual da aplicação.

## 4. Dados iniciais para demonstração

O arquivo `dados_iniciais.sql` contém registros fictícios para apoiar a configuração e os testes do sistema:

- dois clientes de demonstração;
- dois profissionais, com especialidades em estética facial e corporal;
- dois procedimentos de exemplo: limpeza de pele e massagem modeladora.

Esses registros são destinados a testes acadêmicos e não representam dados reais de clientes ou profissionais de uma clínica.

## 5. Implementação inicial do backend

O arquivo `app.py` concentra a aplicação Flask, os modelos do banco de dados e as rotas responsáveis pelas operações do sistema.

Os modelos definidos no código correspondem às entidades Cliente, Profissional, Procedimento e Agendamento. A aplicação utiliza SQLAlchemy para consultar, inserir, atualizar e excluir registros.

### 5.1 Operações de cadastro

Foram estruturadas rotas para as operações de consulta e manutenção dos cadastros:

| Recurso | Operações disponíveis |
|---|---|
| Clientes | Listar, cadastrar, editar e excluir |
| Profissionais | Listar, cadastrar, editar e excluir |
| Procedimentos | Listar, cadastrar, editar e excluir |

As operações utilizam os métodos HTTP GET, POST, PATCH e DELETE, conforme a finalidade de cada requisição.

### 5.2 Operações de agendamento

O backend também possui rotas para:

- listar agendamentos;
- cadastrar um agendamento relacionando cliente, profissional e procedimento;
- atualizar informações de data e horário;
- alterar o status do agendamento;
- excluir um agendamento;
- consultar o histórico de agendamentos de um cliente.

Os status aceitos pelo código são “Agendado”, “Concluído” e “Cancelado”.

### 5.3 Validações identificadas no código

O código disponível apresenta mecanismos de validação, entre eles:

- verificação de campos obrigatórios nos cadastros;
- conversão e validação de valores numéricos de duração e preço dos procedimentos;
- validação do formato de data e horário dos agendamentos;
- verificação da existência dos IDs de cliente, profissional e procedimento informados;
- impedimento de novos agendamentos para profissionais inativos;
- proteção contra a exclusão de clientes, profissionais ou procedimentos que possuam agendamentos vinculados;
- retorno de mensagens em formato JSON quando ocorre erro ou quando uma operação é concluída.

## 6. Interface e wireframes

O repositório contém os arquivos `index.html` e `wireframes.html`.

O arquivo `index.html` apresenta uma página inicial do AgendaEstética, com identificação do sistema, uma breve descrição e atalhos para consultar as rotas de clientes, profissionais, procedimentos e agendamentos.

O arquivo `wireframes.html` registra uma proposta visual inicial para as telas do sistema. O material apresenta:

- painel inicial com indicadores de clientes, profissionais e agendamentos;
- menu lateral com as áreas principais;
- formulário de cadastro de cliente;
- formulário de novo agendamento, com seleção de cliente, profissional e procedimento, além de data, horário e status;
- exemplo de listagem de registros.

Os wireframes servem como representação da organização visual planejada para orientar a construção da interface. Eles não devem ser confundidos com uma comprovação de que todos os elementos demonstrativos já executavam operações nessa versão.

## 7. Testes e documentação da API

O arquivo `AgendaEstetica.postman_collection.json` contém uma coleção de requisições para testar os principais recursos da API no Postman. A coleção inclui exemplos de consulta e cadastro de clientes, profissionais e procedimentos, além de operações de agendamento, atualização de status e exclusão.

A variável `baseUrl` está configurada inicialmente para `http://127.0.0.1:5000`, endereço local utilizado durante a execução da aplicação.

O arquivo `documentacao_api.md` reúne a descrição das rotas, filtros de consulta, exemplos de dados enviados e regras de validação documentadas.

## 8. Organização dos arquivos da etapa

Os principais arquivos relacionados à implementação básica são:

| Arquivo | Finalidade |
|---|---|
| `app.py` | Aplicação Flask, modelos de dados, rotas e validações do backend. |
| `schema.sql` | Estrutura inicial das tabelas do banco de dados. |
| `dados_iniciais.sql` | Registros fictícios para demonstração e testes. |
| `index.html` | Página inicial da aplicação. |
| `wireframes.html` | Representação visual inicial das telas. |
| `requirements.txt` | Dependências necessárias para executar o projeto. |
| `AgendaEstetica.postman_collection.json` | Requisições de exemplo para testar a API. |
| `documentacao_api.md` | Descrição das rotas e orientações de uso da API. |

## 9. Considerações finais da etapa

A implementação básica estabeleceu a estrutura técnica do AgendaEstética. Foram definidos os modelos de dados, os scripts iniciais do banco, os registros fictícios de demonstração, a aplicação Flask, as rotas da API, a página inicial e os wireframes. Também foram organizados recursos para documentar e testar as requisições.

Esses componentes formaram a base para a ampliação das funcionalidades nas etapas seguintes. Durante a evolução do projeto, algumas definições iniciais foram ajustadas, como a regra relacionada aos horários sobrepostos, demonstrando a revisão dos requisitos conforme as necessidades identificadas durante o desenvolvimento.

---

**Base documental:** arquivos técnicos disponíveis na pasta `documentos` do repositório AgendaEstética, especialmente `app.py`, `schema.sql`, `dados_iniciais.sql`, `index.html`, `wireframes.html`, `requirements.txt`, `AgendaEstetica.postman_collection.json` e `documentacao_api.md`. Esta documentação é uma reconstrução retrospectiva da etapa, não um relatório original recuperado.
