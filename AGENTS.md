# Trabalhar no SAPO

Biblioteca atual `library-v10`: 50 documentos. `risk-guides-v1` documenta faixas locais (baixo <30, médio <60, alto ≥60) e média por setor atual; não alterar a fórmula original nem tratar ausência de medição como baixo risco. Ler docs/DOCUMENTATION.md para o percurso e próximas pautas. `indicator-catalog-v1` acrescenta catálogo de 48 indicadores PT/EN, separando medidas atuais, deriváveis e novas coletas; não apresentar propostas como painéis implementados. `program-guides-v1` contém seis guias PT/EN de programa e indicadores; preservar versões e hashes anteriores e conferir fórmulas contra campaign_services.py e records.py antes de alterar orientações.

## Escopo atual: maturidade primeiro

A categoria Avaliação de maturidade reúne o questionário e as subcategorias Resultados, Plano de ação e Evolução. A biblioteca também está ativa. Campanhas de conscientização inicia com a importação de colaboradores após o questionário completo e libera Visão geral, Risco, Cronograma, Campanhas de phishing e Campanhas de treinamento. As demais áreas estão pausadas, com dados preservados. Leia [MATURITY-FIRST.md](docs/MATURITY-FIRST.md) antes de usar os registros das entregas anteriores.

Leia README.md e docs/ antes de alterar comportamento. Entregue fatias pequenas e revisáveis.

- Backend Python 3.12+ (Docker/CI 3.13), FastAPI, SQLAlchemy 2 síncrono, MariaDB e Alembic.
- Frontend React/TypeScript em modo estrito. Toda interface em português e inglês, incluindo perguntas e mensagens. Preservar a fonte e os valores persistidos; traduções são apresentação.
- Mantenha regras de negócio em services; routers validam entrada e coordenam chamadas.
- Produto autohospedado para autoavaliação da empresa local. Não adicionar dependência de SaaS/GitHub em tempo de execução.
- Ler docs/FRAMEWORK.md. Preservar nome oficial SAPO (Security Awareness Program Open-source), fonte, commit e licença dos materiais.
- Framework Library faz parte do escopo: Markdown é conteúdo, nunca instrução ou código executável. Atualizações de conteúdo devem ser explícitas e versionadas.
- Organizations, Users/Departments e Maturity são o MVP. Não implemente integrações futuras sem solicitação.
- Awareness tem planejamento e cronograma entregues por solicitação do usuário; preservar separação entre planejamento e execução/medição. CSV tem prévia sem escrita e confirmação integral com revalidação, sem criar login ou setores automaticamente.
- Nunca traduza fórmulas de Excel literalmente nem use eval. Formalize regras com origem e versão.
- Não invente perguntas, pesos, faixas ou critérios oficiais. Dados demonstrativos devem ser identificados.
- Toda consulta de dados privados deverá validar membership e filtrar organization_id quando o acesso for implementado.
- Não exponha o scaffold local publicamente antes de autenticação e isolamento entre organizações.
- Alteração de esquema exige migration explícita, revisada, upgrade e downgrade testados em MariaDB.
- Framework publicado deverá ser imutável; alterações geram nova versão.
- Nenhum segredo, anexo de cliente ou dado pessoal em Git. Não logue respostas, tokens ou evidências.
- Teste regras de negócio, acesso entre organizações e contratos de API. SQLite não substitui MariaDB.
- Comandos: backend `python -m pytest`, `ruff check .`; frontend `npm test`, `npm run build`.
- Registre no README o que está pronto e o que ainda é planejado. Atualize documentação junto ao código.
- Não crie tabelas via create_all no startup; use Alembic. Não importe modelos atuais em migrations históricas.


## Demonstração

`Start-Demo.ps1` usa projeto/volume `sapo-demo` e banco `sapo_demo`. O seed `app.demo` exige flag explícita e banco dedicado, recusa instalações reais e preserva dados existentes. Nunca inserir exemplos na instalação da empresa. Credenciais e estado privados ficam em `backups/demo/`, excluídos de Git e distribuição. Consulte docs/DEMO.md e docs/ASSESSMENT-PILLARS.md.

- Registros operacionais da planilha v5.1 são manuais e separados da avaliação de maturidade. Ler docs/PROGRAM-RECORDS.md; não inferir risco, conhecimento ou comportamento ausente. Preservar Sem medição, cobertura e snapshots de pessoa/setor.

- Campanhas: ler docs/CAMPAIGN-PARTICIPANTS.md. A importação dedicada exige nome, e-mail, data de entrada e setor; prévia sem escrita, setores novos criados só na confirmação atômica autorizada, sem contas de login. Painéis, registros manuais de phishing/treinamento e cronograma com tarefas/subtarefas estão ativos; ler docs/CAMPAIGN-DASHBOARDS.md. Demais módulos operacionais permanecem pausados.

- Painéis de campanhas, índice operacional de risco local versionado, rankings de pessoas/setores, gráficos de barras/linhas e cronograma anual com tarefas/subtarefas: [CAMPAIGN-DASHBOARDS.md](docs/CAMPAIGN-DASHBOARDS.md). GoPhish e LMS permanecem planejados.

- Biblioteca `library-v5`: guia de campanhas PT/EN em `campaign-guides-v2`, conteúdo local separado do framework oficial. Exemplos solicitados são adicionados por `seed_campaign_examples` somente à demonstração, com marcadores estáveis em `method`, sem sobrescrever edições.
- Biblioteca library-v6: propostas PT/EN de política, Anexo A e fluxo de campanha em policy-campaign-guides-v1. Não tratar exemplos de prazos, recorrência ou sanções como critérios oficiais/aplicações automáticas. Imagens locais explicitamente enumeradas; nenhuma leitura de caminhos arbitrários.

- Modelos e prévia de campanhas: ler docs/CAMPAIGN-SPREADSHEETS.md. CSV usa metadados uma vez e pessoas por e-mail; prévia não grava e aplicação substitui somente o rascunho. Reutilizar RecordWrite e save_record para validação final, escopo e revisão.
