# Etapa 4 — Entrega final

**Projeto:** AgendaEstética — Sistema Web de Agendamento e Gestão de Atendimentos para Clínicas de Estética  
**Aluno:** Paulo Henrique Rigo  
**Curso:** Análise e Desenvolvimento de Sistemas — UCEFF

## 1. Objetivo da etapa

A etapa final reúne a aplicação, a documentação, os diagramas, os testes e os materiais de apresentação do AgendaEstética. O objetivo é disponibilizar uma versão executável e organizada para revisão, demonstrando as principais funcionalidades implementadas ao longo do Projeto Integrador.

## 2. Aplicação e execução

A aplicação é executada localmente com Python, Flask, Flask-SQLAlchemy e SQLite. As instruções de instalação e execução estão no arquivo `README.md` desta pasta. O servidor Flask foi ajustado para iniciar com o modo de depuração desativado por padrão. O modo de depuração só é ativado de forma explícita pela variável de ambiente `FLASK_DEBUG=1`, durante desenvolvimento.

O sistema inclui cadastros de clientes, profissionais e procedimentos, registro e consulta de agendamentos, atualização de status, validações e consulta do histórico de um cliente por meio da API. A regra atual permite agendamentos coincidentes ou sobrepostos.

## 3. Materiais organizados

| Material | Arquivo ou localização |
|---|---|
| Código-fonte | `app.py` e `templates/index.html` |
| Dependências | `requirements.txt` |
| Estrutura do banco | `schema.sql` |
| Dados fictícios | `dados_iniciais.sql` |
| Testes automatizados | `test_app.py` |
| Coleção de testes da API | `AgendaEstetica.postman_collection.json` |
| Documentação da API | `documentacao_api.md` |
| Planejamento e histórico das etapas | `ETAPA_1.md`, `ETAPA_2.md`, `ETAPA_3.md` |
| Diagramas | `DIAGRAMAS_MER_UML.md` |
| Orientações de execução | `README.md` |

Os arquivos complementares preparados para a submissão são: `Apresentacao_Final_AgendaEstetica.pdf` (slides da apresentação), `Documento_Apresentacao_Final_AgendaEstetica.pdf` (descrição detalhada do projeto), `Diagramas_MER_UML_AgendaEstetica.pdf` (MER e UML), `Evidencias_Etapa_3_AgendaEstetica.pdf` (capturas das telas e da API) e `Relatorio_de_Testes_AgendaEstetica.pdf` (resultados dos testes). Esses PDFs precisam ser enviados à pasta `documentos` do repositório e anexados na plataforma virtual, conforme os campos disponíveis.

## 4. Verificação e resultados

Foram executados cinco testes automatizados no ambiente local, cobrindo listagem de clientes, criação de agendamento, permissão para horários sobrepostos, validação de campo obrigatório e proteção contra exclusão de cliente vinculado. Os cinco testes foram aprovados.

Também foram realizadas verificações manuais das telas de clientes, profissionais, procedimentos e agendamentos. A consulta à rota `GET /api/historico/3` retornou quatro agendamentos associados ao cliente consultado.

As capturas de tela e os resultados estão organizados no documento separado de evidências.

## 5. Limitações conhecidas

- A aplicação está preparada para execução local, mas ainda não foi implantada em servidor público.
- Não há autenticação de usuários nem perfis de acesso.
- O histórico do cliente está disponível na API, mas não há botão específico para essa consulta na interface.
- O banco SQLite é local e não possui rotina automática de backup.
- A aplicação não deve ser disponibilizada publicamente sem implementar autenticação, controle de permissões, proteção adicional e revisão de implantação.

## 6. Produção científica

Foi elaborado um artigo técnico-científico com o título **“Desenvolvimento de um sistema web para organização de agendamentos em clínicas de estética e cirurgia plástica: o projeto AgendaEstética”**. O texto apresenta a fundamentação sobre sistemas digitais de agendamento, a metodologia de desenvolvimento, as tecnologias utilizadas, as funcionalidades implementadas, os testes realizados e as limitações da versão atual.

O artigo contextualiza o sistema para uma clínica de estética e cirurgia plástica, mas delimita sua finalidade atual à organização administrativa de cadastros e agendamentos. Não atribui à aplicação recursos de prontuário, gestão cirúrgica ou acompanhamento clínico que não foram implementados. As versões finais em DOCX e PDF devem ser incluídas nesta pasta e anexadas à plataforma virtual, conforme as orientações do professor.

## 7. Repositório

https://github.com/paulohenrique997/agenda-estetica
