# AgendaEstética — Etapa 3

## Objetivo desta etapa
A Etapa 3 revisa a implementação anterior, aproxima o produto do escopo planejado e prepara o projeto para a etapa de conclusão, com melhoria da interface, ampliação das operações e roteiro de verificação.

## O que foi aprimorado
- Interface web integrada à API para cadastro e consulta de clientes, profissionais e procedimentos.
- Cadastro e consulta de agendamentos com seleção de registros existentes.
- Edição e exclusão de clientes, profissionais e procedimentos.
- Atualização de status e exclusão de agendamentos.
- Consulta de agenda com filtros por data, status, cliente e profissional via API.
- Histórico de agendamentos por cliente.
- Validação de campos obrigatórios, tipos numéricos, referências e status.
- Verificação de conflito de horários considerando a duração do procedimento.
- Proteção contra exclusão de cadastros que possuem agendamentos vinculados.
- Mensagens de retorno em JSON e interface.

## Matriz de acompanhamento do escopo
| Item planejado | Situação após a Etapa 3 |
|---|---|
| Cadastro e consulta de clientes | Implementado |
| Cadastro e consulta de profissionais | Implementado |
| Cadastro e consulta de procedimentos | Implementado |
| Cadastro e consulta de agendamentos | Implementado |
| Edição e exclusão de cadastros | Implementado na API e interface |
| Atualização/cancelamento de agendamentos | Implementado |
| Histórico por cliente | Implementado via API |
| Validação de dados e conflitos | Implementado na API |
| Testes de execução no ambiente do aluno | Pendente de confirmação local |
| Evidências reais de execução e capturas de tela | Devem ser coletadas após executar o projeto |

## Como executar
Requer Python 3.10 ou superior.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Instale as dependências e execute:
```bash
pip install -r requirements.txt
python app.py
```

Acesse http://127.0.0.1:5000. O SQLite `agenda_estetica.db` é criado localmente na primeira inicialização.

## Verificações recomendadas
1. Cadastrar um cliente, um profissional e um procedimento.
2. Criar um agendamento com os três registros.
3. Tentar criar outro agendamento para o mesmo profissional em horário sobreposto.
4. Alterar o status para Concluído e depois Cancelado.
5. Consultar os agendamentos com filtros pela API.
6. Consultar `/api/historico/1` usando um cliente existente.
7. Tentar excluir um cliente que possua agendamento vinculado e confirmar o bloqueio.
8. Excluir um registro sem vínculos e confirmar a resposta.

## Endpoints
- GET/POST `/api/clientes`; PATCH/DELETE `/api/clientes/<id>`
- GET/POST `/api/profissionais`; PATCH/DELETE `/api/profissionais/<id>`
- GET/POST `/api/procedimentos`; PATCH/DELETE `/api/procedimentos/<id>`
- GET/POST `/api/agendamentos`; PATCH/DELETE `/api/agendamentos/<id>`
- GET `/api/historico/<cliente_id>`

## Limitações e próximos passos
A aplicação é uma versão acadêmica local, sem autenticação, perfis de acesso, envio de notificações ou implantação em servidor público. A validação de conflitos considera a duração cadastrada de cada procedimento. Antes da apresentação final, executar os cenários acima no ambiente de desenvolvimento, registrar evidências reais e revisar o conteúdo do relatório e do pitch. Não inserir dados pessoais ou dados reais de pacientes.

## Organização
- `app.py`: backend Flask, modelos e rotas.
- `templates/index.html`: interface integrada.
- `schema.sql` e `dados_iniciais.sql`: scripts de referência para banco local.
- `documentacao_api.md`: catálogo de rotas e exemplos.
- `ETAPA_3.md`: relatório de evolução e validação.
