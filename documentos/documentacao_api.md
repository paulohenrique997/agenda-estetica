# Documentação da API — AgendaEstética

## Execução

Na pasta `documentos`, instale as dependências e execute `python app.py`. Acesse `http://127.0.0.1:5000`.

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

A rota GET `/api/agendamentos` aceita `data`, `status`, `cliente_id` e `profissional_id` como parâmetros de consulta. Exemplo: `/api/agendamentos?data=2026-12-01&status=Agendado`.

## Regras e validações

- Campos obrigatórios e formatos são validados.
- IDs de cliente, profissional e procedimento devem existir.
- Profissionais inativos não podem receber novos agendamentos.
- Cada procedimento possui um horário fixo sugerido (`horario_fixo`, formato `HH:MM`), preenchido automaticamente na interface ao selecionar o procedimento. O horário do agendamento continua editável.
- A agenda impede sobreposição de horários considerando a duração do procedimento.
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

Respostas de erro usam JSON com `sucesso: false` e `mensagem`. Códigos comuns: 400 (dados inválidos), 404 (recurso não encontrado) e 409 (conflito de horário ou vínculo).
