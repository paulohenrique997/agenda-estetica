# Etapa 3 — Evolução e preparação para conclusão

**Projeto:** AgendaEstética — Sistema Web de Agendamento e Gestão de Atendimentos para Clínicas de Estética  
**Aluno:** Paulo Henrique Rigo  
**Curso:** Análise e Desenvolvimento de Sistemas — UCEFF  
**Etapa:** 3 — Aprimoramento, revisão e preparação para conclusão

## 1. Revisão do planejamento

O projeto tem como finalidade apoiar a organização de clínicas de estética por meio do gerenciamento de clientes, profissionais, procedimentos e agendamentos. Na revisão da versão anterior, verificou-se que a API já permitia operações básicas de cadastro e consulta, além de atualização e exclusão de agendamentos. Entretanto, a interface era apenas uma página inicial com links para respostas da API, e as operações de manutenção dos demais cadastros ainda não estavam disponíveis.

## 2. Evolução realizada

Nesta etapa, a interface foi ampliada para permitir a utilização das principais funções diretamente pelo navegador. Foram incluídos formulários e listagens para clientes, profissionais, procedimentos e agendamentos. Também foram adicionadas operações de edição e exclusão para os cadastros, atualização de status dos agendamentos e mensagens de retorno ao usuário.

No backend, foram ampliadas as rotas de manutenção, incluídas validações de campos obrigatórios e referências, filtros para consulta de agendamentos e uma rota para consultar o histórico de um cliente. Também foi incluído um horário fixo no cadastro de procedimentos; ao selecionar um procedimento no formulário de agendamento, esse horário é sugerido automaticamente, mas permanece editável. O sistema permite cadastrar agendamentos em horários coincidentes, inclusive para o mesmo profissional, conforme definido nos requisitos do projeto. Cadastros vinculados a agendamentos não podem ser excluídos, evitando referências inválidas.

## 3. Relação com o escopo inicial

| Funcionalidade | Resultado |
|---|---|
| Gerenciar clientes | Cadastro, consulta, edição e exclusão |
| Gerenciar profissionais | Cadastro, consulta, edição e exclusão |
| Gerenciar procedimentos | Cadastro, consulta, edição e exclusão |
| Gerenciar agendamentos | Cadastro, consulta, edição, atualização de status e exclusão |
| Consultar histórico | Consulta do histórico por cliente |
| Permitir horários coincidentes | O sistema aceita agendamentos em horários sobrepostos |

## 4. Qualidade técnica

A aplicação mantém a arquitetura baseada em Python, Flask, Flask-SQLAlchemy e SQLite. A interface utiliza HTML, CSS e JavaScript, comunicando-se com o backend por requisições HTTP e respostas JSON. Foram mantidos os scripts SQL e a coleção Postman da etapa anterior como materiais de apoio. Os dados demonstrativos devem ser fictícios.

## 5. Testes e revisão

### 5.1 Testes automatizados

Foram elaborados e executados cinco testes automatizados no ambiente local:

1. Listagem de clientes.
2. Criação de agendamento.
3. Permissão para cadastrar agendamentos em horários sobrepostos.
4. Validação de campo obrigatório no cadastro de clientes.
5. Impedimento de exclusão de cliente que possui agendamento vinculado.

**Resultado:** os cinco testes automatizados foram aprovados.

### 5.2 Testes manuais da aplicação

Além dos testes automatizados, foram realizadas verificações manuais na interface. O responsável pelo projeto confirmou o funcionamento das telas e das operações principais, incluindo:

- visualização e manutenção dos cadastros de clientes, profissionais e procedimentos;
- criação e edição de agendamentos;
- cancelamento e atualização de status;
- consulta do histórico do cliente;
- cadastro de agendamentos em horários coincidentes ou sobrepostos, inclusive para o mesmo profissional.

A rota de consulta de clientes (`GET /api/clientes`) foi acessada no navegador e retornou os registros cadastrados. Em seguida, a rota `GET /api/historico/3` foi testada após a reinicialização do servidor. A resposta foi bem-sucedida e retornou quatro agendamentos associados ao cliente de identificador 3, com dados de data, horário, procedimento, profissional, observações e status.

### 5.3 Evidências reunidas

Durante a conferência foram recebidas capturas de tela das seguintes áreas e operações:

1. Painel inicial e gerenciamento de clientes.
2. Gerenciamento de profissionais.
3. Gerenciamento de procedimentos.
4. Cadastro e listagem de agendamentos.
5. Resposta da API com a listagem de clientes.
6. Resposta da API com o histórico do cliente de ID 3, contendo quatro registros.

As imagens demonstram a interface e as respostas da API durante a verificação manual. Devem ser inseridas no conjunto de evidências ou no documento de entrega, conforme o formato solicitado pelo professor.

## 6. Pendências para a entrega

- Organizar as capturas de tela recebidas em um documento de evidências ou no relatório da etapa.
- Conferir a consistência entre os diagramas, o banco de dados e a versão final da aplicação.
- Conferir a documentação e os arquivos do repositório após as últimas alterações.
- Referenciar o repositório atualizado na Plataforma Virtual UCEFF (Connect), conforme as orientações da entrega.
- Preparar para a etapa final o projeto compactado, o documento explicativo, os diagramas, as evidências e o pitch de apresentação, conforme solicitado para a entrega final.

## 7. Considerações da etapa

A Etapa 3 ampliou a implementação para aproximá-la do escopo definido no planejamento. O sistema passou a oferecer uma interface integrada para as principais operações, além de validações relacionadas aos cadastros e agendamentos. Os cinco testes automatizados foram aprovados e as principais operações foram confirmadas por testes manuais, incluindo a consulta de histórico, cuja API retornou quatro registros para o cliente consultado. A organização final das evidências e a revisão dos materiais de entrega permanecem como atividades de fechamento.

---

**Base documental:** arquivos técnicos disponíveis na pasta `documentos` do repositório AgendaEstética, incluindo o código da aplicação, os scripts SQL, a documentação da API e os testes automatizados, complementados pelas verificações manuais e capturas de tela apresentadas durante a revisão da etapa.
