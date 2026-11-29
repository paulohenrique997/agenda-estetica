# Etapa 3 — Evolução e preparação para conclusão

**Projeto:** AgendaEstética — Sistema Web de Agendamento e Gestão de Atendimentos para Clínicas de Estética  
**Aluno:** Paulo Henrique Rigo  
**Curso:** Análise e Desenvolvimento de Sistemas — UCEFF  
**Etapa:** 3 — Aprimoramento, revisão e preparação para conclusão

## 1. Revisão do planejamento

O projeto tem como finalidade apoiar a organização de clínicas de estética por meio do gerenciamento de clientes, profissionais, procedimentos e agendamentos. Na revisão da versão anterior, verificou-se que a API já permitia operações básicas de cadastro e consulta, além de atualização e exclusão de agendamentos. Entretanto, a interface era apenas uma página inicial com links para respostas da API, e as operações de manutenção dos demais cadastros ainda não estavam disponíveis.

## 2. Evolução realizada

Nesta etapa, a interface foi ampliada para permitir a utilização das principais funções diretamente pelo navegador. Foram incluídos formulários e listagens para clientes, profissionais, procedimentos e agendamentos. Também foram adicionadas operações de edição e exclusão para os cadastros, atualização de status dos agendamentos e mensagens de retorno ao usuário.

No backend, foram ampliadas as rotas de manutenção, incluídas validações de campos obrigatórios e referências, filtros para consulta de agendamentos e uma rota para consultar o histórico de um cliente. A verificação de disponibilidade passou a considerar a duração cadastrada do procedimento, evitando sobreposição de atendimentos para o mesmo profissional. Também foi incluído um horário fixo no cadastro de procedimentos; ao selecionar um procedimento no formulário de agendamento, esse horário é sugerido automaticamente, mas permanece editável. Cadastros vinculados a agendamentos não podem ser excluídos, evitando referências inválidas.

## 3. Relação com o escopo inicial

| Funcionalidade | Resultado |
|---|---|
| Gerenciar clientes | Cadastro, consulta, edição e exclusão |
| Gerenciar profissionais | Cadastro, consulta, edição e exclusão |
| Gerenciar procedimentos | Cadastro, consulta, edição e exclusão |
| Gerenciar agendamentos | Cadastro, consulta, atualização de status e exclusão |
| Consultar histórico | Endpoint de histórico por cliente |
| Evitar conflito de agenda | Validação de sobreposição por duração |

## 4. Qualidade técnica

A aplicação mantém a arquitetura baseada em Python, Flask, Flask-SQLAlchemy e SQLite. A interface utiliza HTML, CSS e JavaScript, comunicando-se com o backend por requisições HTTP e respostas JSON. Foram mantidos os scripts SQL e a coleção Postman da etapa anterior como materiais de apoio. Os dados demonstrativos devem ser fictícios.

## 5. Plano de testes e revisão

Os cenários de verificação previstos são:
1. Inicializar a aplicação e acessar a página inicial.
2. Cadastrar e consultar cliente, profissional e procedimento.
3. Editar e excluir registros que não possuam vínculos.
4. Criar agendamento com referências válidas.
5. Tentar cadastrar horários sobrepostos para o mesmo profissional.
6. Atualizar o status de um agendamento.
7. Consultar agenda com filtros e histórico por cliente.
8. Tentar excluir um cadastro utilizado em agendamento.

**Situação dos testes:** os cenários acima constituem o roteiro de validação. A execução deve ser realizada no ambiente local do aluno e as evidências (capturas de tela e respostas do Postman) devem ser adicionadas após a confirmação dos resultados. Não se declara aprovação de testes que ainda não tenham sido executados nesse ambiente.

## 6. Pendências para a etapa final

- Executar os cenários de teste no computador de desenvolvimento.
- Registrar capturas de tela da interface e das operações da API.
- Conferir a consistência entre os diagramas, o banco e as funcionalidades finais.
- Revisar o README e a documentação técnica.
- Preparar o relatório final com evidências de cada etapa.
- Gravar o pitch de 7 a 10 minutos demonstrando o sistema em funcionamento.

## 7. Considerações da etapa

A Etapa 3 ampliou a implementação para aproximá-la do escopo definido no planejamento. O sistema passou a oferecer uma interface integrada para as principais operações e regras de validação relacionadas aos agendamentos. A próxima etapa deve concentrar-se na execução e documentação dos testes, coleta de evidências, revisão geral e preparação da apresentação final.
