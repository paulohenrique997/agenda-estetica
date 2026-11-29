# AgendaEstética — Projeto Integrador

## Sobre o projeto
O AgendaEstética é uma aplicação web acadêmica para apoiar a organização de clientes, profissionais, procedimentos e agendamentos de uma clínica de estética.

## Funcionalidades disponíveis
- Cadastro, consulta, edição e exclusão de clientes.
- Cadastro, consulta, edição e exclusão de profissionais.
- Cadastro, consulta, edição e exclusão de procedimentos.
- Cadastro, consulta, atualização e exclusão de agendamentos.
- Consulta de agenda com filtros por data, status, cliente e profissional via API.
- Consulta do histórico de agendamentos por cliente.
- Sugestão de horário fixo ao selecionar um procedimento, mantendo o horário editável.
- Validação de campos obrigatórios, valores, datas, horários e referências.
- Impedimento de novos agendamentos para profissionais inativos.
- Proteção contra exclusão de cadastros que possuam agendamentos vinculados.
- Permissão para registrar agendamentos em horários coincidentes ou sobrepostos, conforme a regra definida para o projeto.

## Tecnologias
- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML, CSS e JavaScript

## Diagramas e documentação final\n- `DIAGRAMAS_MER_UML.md`: MER, diagrama de caso de uso e diagrama de sequência atualizados.\n- `ETAPA_1.md` a `ETAPA_4.md`: documentação das quatro etapas do projeto.\n- `schema.sql`: estrutura de referência sem restrição de horário único, alinhada à regra atual de horários sobrepostos.\n\n## Como executar localmente
Requer Python 3.10 ou superior.

Na pasta `documentos`, crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows:

```bash
.venv\Scripts\activate
```

No Linux/macOS:

```bash
source .venv/bin/activate
```

Instale as dependências e inicie a aplicação:

```bash
pip install -r requirements.txt
python app.py
```

Acesse http://127.0.0.1:5000. O banco SQLite `agenda_estetica.db` é criado localmente na primeira inicialização. O servidor inicia com o modo de depuração desativado; para habilitá-lo somente durante o desenvolvimento, defina `FLASK_DEBUG=1`.

## Testes automatizados
Na pasta `documentos`, execute:

```bash
python -m unittest -v test_app.py
```

O arquivo `test_app.py` contém cinco testes automatizados: listagem de clientes, criação de agendamento, permissão para horários sobrepostos, validação de campo obrigatório e proteção contra exclusão de cliente com agendamento vinculado.

## Endpoints principais
- GET/POST `/api/clientes`; PATCH/DELETE `/api/clientes/<id>`
- GET/POST `/api/profissionais`; PATCH/DELETE `/api/profissionais/<id>`
- GET/POST `/api/procedimentos`; PATCH/DELETE `/api/procedimentos/<id>`
- GET/POST `/api/agendamentos`; PATCH/DELETE `/api/agendamentos/<id>`
- GET `/api/historico/<cliente_id>`

A rota de listagem de agendamentos aceita os filtros `data`, `status`, `cliente_id` e `profissional_id`.

## Limitações e próximos passos
Esta é uma versão acadêmica que ainda precisa de revisão e validação final. A aplicação não possui autenticação ou perfis de acesso, envio automático de notificações nem implantação em servidor público. Antes da entrega final, devem ser executados os cenários manuais restantes, registradas evidências reais da interface e da API e revisada a documentação.

Não inserir dados pessoais ou dados reais de pacientes.

## Organização dos arquivos
- `app.py`: backend Flask, modelos e rotas.
- `templates/index.html`: interface da aplicação.
- `schema.sql` e `dados_iniciais.sql`: scripts SQL de referência.
- `requirements.txt`: dependências.
- `test_app.py`: testes automatizados.
- `AgendaEstetica.postman_collection.json`: coleção de requisições para Postman.
- `documentacao_api.md`: documentação da API.
- `ETAPA_1.md`, `ETAPA_2.md` e `ETAPA_3.md`: documentação das etapas do projeto.
