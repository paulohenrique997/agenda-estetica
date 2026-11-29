# Documentação da API — AgendaEstética

## Execução

Na pasta `documentos`, instale as dependências e execute:

```bash
pip install -r requirements.txt
python app.py
```

Acesse `http://127.0.0.1:5000`.

## Rotas disponíveis

| Método | Rota | Descrição |
|---|---|---|
| GET, POST | `/api/clientes` | Listar e cadastrar clientes |
| PATCH, DELETE | `/api/clientes/<id>` | Editar e excluir clientes sem vínculos |
| GET, POST | `/api/profissionais` | Listar e cadastrar profissionais |
| PATCH, DELETE | `/api/profissionais/<id>` | Editar e excluir profissionais sem vínculos |
| GET, POST | `/api/procedimentos` | Listar e cadastrar procedimentos |
| PATCH, DELETE | `/api/procedimentos/<id>` | Editar e excluir procedimentos sem vínculos |
| GET, POST | `/api/agendamentos` | Listar e cadastrar agendamentos |
| PATCH, DELETE | `/api/agendamentos/<id>` | Atualizar status/data/horário e excluir |
| GET | `/api/historico/<cliente_id>` | Consultar histórico de um cliente |

## Filtros de agendamento

A rota GET `/api/agendamentos` aceita `data`, `status`, `cliente_id` e `profissional_id` como parâmetros de consulta.

Exemplo:

```text
/api/agendamentos?data=2026-12-01&status=Agendado
```

## Regras e validações identificadas no código

- Campos obrigatórios dos cadastros são verificados.
- Os IDs de cliente, profissional e procedimento devem existir para criar um agendamento.
- Profissionais inativos não podem receber novos agendamentos.
- A duração do procedimento deve ser positiva e o valor não pode ser negativo.
- O horário fixo do procedimento, quando informado, deve seguir o formato `HH:MM`.
- A data e o horário do agendamento devem seguir os formatos `AAAA-MM-DD` e `HH:MM`.
- Agendamentos em horários coincidentes ou sobrepostos são permitidos, conforme a regra definida para o projeto.
- Cadastros vinculados a agendamentos não podem ser excluídos.
- Status aceitos: `Agendado`, `Concluído` e `Cancelado`.

## Exemplo de criação de agendamento

```json
{
  "cliente_id": 1,
  "profissional_id": 1,
  "procedimento_id": 1,
  "data": "2026-12-01",
  "horario": "09:00",
  "observacoes": "Registro fictício para teste"
}
```

As respostas de erro utilizam JSON com `sucesso: false` e `mensagem`. Entre os códigos utilizados estão 400 (dados inválidos), 404 (recurso não encontrado) e 409 (falha ao salvar ou tentativa de excluir registro vinculado).
