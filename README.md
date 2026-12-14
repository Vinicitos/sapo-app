# SAPO · v1.0.0

Aplicação: [Vinicitos/sapo-app](https://github.com/Vinicitos/sapo-app). Framework de referência: [Vinicitos/sapo_security_awareness](https://github.com/Vinicitos/sapo_security_awareness).

Biblioteca atual: **50 documentos PT/EN**, com guias de planejamento anual, phishing, treinamentos, indicadores, risco e revisão do programa. Veja [o índice de documentação](docs/DOCUMENTATION.md).

## Consultar ou executar

- **Só consultar o framework:** abra [biblioteca/README.md](biblioteca/README.md). A pasta contém os 50 documentos PT/EN, imagens, índice por categoria e licença; pode ser copiada sem a aplicação.
- **Rodar o SAPO:** siga [COMO-RODAR.md](docs/COMO-RODAR.md). A mesma edição dos documentos aparece na Biblioteca da aplicação.

## Questionário para consulta

As 73 perguntas de maturidade estão disponíveis em tabelas, com contexto, relação entre itens e opções de resposta: [Português](biblioteca/pt-BR/maturity-questions.md) · [English](biblioteca/en/maturity-questions.md). A leitura não exige executar a aplicação.

## Pontuação e interpretação

Guia completo de cálculo, faixas, agregação, gráficos e evolução, com indicadores de campanhas, cobertura e índice de risco: [Português](biblioteca/pt-BR/scoring-and-interpretation.md) · [English](biblioteca/en/scoring-and-interpretation.md).

Catálogo de 48 indicadores, com motivo da coleta, fórmula, unidade, direção e disponibilidade: [Português](biblioteca/pt-BR/indicator-catalog.md) · [English](biblioteca/en/indicator-catalog.md). Inclui tempo até o primeiro reporte, áreas com mais de 50% de pessoas afetadas, recorrência e aprendizagem. Medidas propostas não são calculadas automaticamente; horários e testes exigem coleta adicional.

## Escopo atual: maturidade primeiro

A categoria Avaliação de maturidade reúne o questionário e as subcategorias Resultados, Plano de ação e Evolução. A biblioteca também está ativa. Campanhas de conscientização inicia com a importação de colaboradores após o questionário completo e libera Visão geral, Risco, Cronograma, Campanhas de phishing e Campanhas de treinamento. As demais áreas estão pausadas, com dados preservados. Leia [MATURITY-FIRST.md](docs/MATURITY-FIRST.md) antes de usar os registros das entregas anteriores.


Security Awareness Program Open-source: aplicação local para uma empresa avaliar a maturidade do seu programa, consultar o framework e acompanhar ações. Interface completa PT/EN, com dados preservados no MariaDB.

A demonstração utiliza nomes simulados plausíveis para participantes e administrador, mantendo identificação e domínio de e-mail de teste. Veja [Demonstração](docs/DEMO.md).

## Usabilidade

Tarefas, histórico e campanhas oferecem cartões ou lista, com preferência preservada no navegador. A lista de tarefas usa tabela; campanhas mostram o tipo por ícone e texto, e seus dados abrem na caixa Informações da campanha. Edições e evidências usam janelas com fundo desfocado. Em Evolução, selecione várias questões de tarefas concluídas para registrar um só ciclo R1, R2… com resposta e evidência individuais. Identificadores de integridade ficam nos registros, sem ocupar as telas. Também há revisão explícita antes do envio, comparação Inicial/Atual, edição e inativação de participantes, seleção por setor, orientação de recuperação de acesso e filtros preservados no navegador. Veja [os critérios de interação](docs/UX.md).

## Rodar

Instale Docker Desktop com containers Linux e execute nesta pasta:

```powershell
.\Start-SAPO.ps1
```

Linux/macOS: `sh start-sapo.sh`. A primeira instalação baixa imagens/dependências. Abra **http://localhost:5173**, configure a empresa e o administrador. Não existe senha padrão. O instalador gera a senha do banco e preserva `.env` e os dados nas execuções seguintes.

Nesta máquina, a instalação existente usa **http://localhost:5174** e API 8001. A configuração privada define as portas. Banco/API estão limitados a 127.0.0.1.

Guia completo: [COMO-RODAR.md](docs/COMO-RODAR.md). Operação e recuperação: [OPERATIONS.md](docs/OPERATIONS.md). Aceite e limites da versão: [V1.md](docs/V1.md). Evidências de verificação: [VALIDATION.md](docs/VALIDATION.md).

## Demonstração preenchida

Execute `./Start-Demo.ps1` para abrir uma instalação separada em **http://localhost:5175**, com conta administrativa, 73 respostas, evidências fictícias, ações, pessoas e planejamento. A senha é gerada em `backups/demo/ACESSO.txt`; reiniciar preserva as edições. Guia: [DEMO.md](docs/DEMO.md).

Os três pilares — maturidade, conhecimento e comportamento — são explicados em [ASSESSMENT-PILLARS.md](docs/ASSESSMENT-PILLARS.md). A aplicação entrega maturidade; instrumentos de conhecimento e comportamento ainda estão planejados.

## Usar

1. Configure a empresa e sua conta administrativa na instalação vazia, ou entre com a conta existente.
2. Inicie a avaliação de maturidade, responda os quatro domínios e salve as respostas. A biblioteca pode ser consultada durante o preenchimento.
3. Com todas as 73 respostas salvas, clique **Ver resultado**. A visão geral apresenta seu diagnóstico e o resultado após revisar os critérios locais de cálculo.
4. No Plano de ação, atribua responsáveis e prazos às tarefas geradas. Conclua com evidência e reavalie a questão para acompanhar a Evolução. As demais funções estão pausadas nesta fase. Consulte [MATURITY-FIRST.md](docs/MATURITY-FIRST.md).

## Capacidades construídas (o escopo ativo está acima)

- FastAPI, SQLAlchemy 2, MariaDB 11.4 e migrations Alembic 0001–0011; React/TypeScript e Nginx.
- Importação CSV em Pessoas e setores, com prévia, erros por linha e confirmação integral: [CSV-IMPORT.md](docs/CSV-IMPORT.md).
- Planejamento do programa: objetivos, público, temas, responsáveis, período, cronograma e indicadores/metas; edição/arquivamento e vínculo opcional à avaliação. [PLANNING.md](docs/PLANNING.md).
- Empresa única por instalação, configuração inicial transacional, administrador e autorização por membership.
- Criar/listar contas administrativas adicionais em PT/EN, com senha confirmada, e-mail único e sessão de quem cadastra preservada.
- Senhas scrypt, sessões de oito horas em cookie HttpOnly/SameSite Strict, hash de token no banco, bloqueio após cinco erros e proteção de escrita por cabeçalho próprio. CORS desabilitado.
- Setores: cadastrar, renomear e excluir somente quando vazios. Colaboradores: cadastrar, editar, transferir e inativar; e-mail único na empresa, setor autorizado e revisão concorrente.
- 73 perguntas, quatro observações opcionais, escalas/evidências e salvamento atômico com detecção de alterações concorrentes.
- Política local imutável, cálculo reproduzível, snapshot de respostas/notas/critério/resultado, aprovação e conclusão identificadas por administrador e horário; verificação de integridade SHA-256.
- Diagnóstico qualitativo e ações com snapshots da resposta e Markdown escolhido. Uma ação por pergunta nesta versão.
- Biblioteca PT/EN em Comece aqui (4 textos por idioma), Avaliação de maturidade (9), Políticas (2), Campanhas (5) e Indicadores (4), incluindo catálogo de indicadores. Consulta local, tabelas/links/diagrama, versões e hashes preservados; HTML ignorado e imagens remotas bloqueadas.
- Backup binário com manifesto/checksum, validação em banco temporário, ativação com banco anterior preservado, rollback em falha e recuperação administrativa pelo console.
- Dependências backend em `requirements.lock`, frontend em `package-lock.json`, testes e CI configurado.

## Critérios de maturidade

A planilha é referência de catálogo, não um motor de fórmulas. A proposta `source-review-v1` corrige divergências documentadas em [METHODOLOGY-REVIEW.md](docs/METHODOLOGY-REVIEW.md). A empresa decide explicitamente usar os critérios e escolhe resultado somente por domínio, média de domínios ou proporção dos pontos.

**A aprovação local não publica uma metodologia oficial do framework.** O catálogo `source-v1` permanece referência. Não há regra para N/A nem faixa geral; perguntas devem ser aplicáveis e completamente respondidas para concluir. Score normalizado 0–5 é apresentado com até duas casas; o cálculo preserva precisão e frações da agregação. Nenhuma fórmula Excel é executada.

## Operação

`docker compose stop` pausa; `docker compose up -d --wait` retoma. `docker compose down` preserva o volume. **Não execute `down -v` na instalação da empresa: apaga o banco.**

```powershell
.\Backup-SAPO.ps1
.\Restore-SAPO.ps1 -BackupFile 'caminho.sql' -ValidateOnly
.\Restore-SAPO.ps1 -BackupFile 'caminho.sql'
.\Recover-Admin.ps1
```

Leia o guia antes de restaurar. Backup contém dados privados e hashes de senhas; não é criptografado. Preserve `.sql` e `.sql.json` juntos e guarde `.env`/versão do código separadamente. Recuperação lê senha no console sem eco, revoga sessões e preserva avaliações. O pacote não inclui credenciais, backups ou a planilha original.

## Desenvolvimento

Python 3.12+ (Docker/CI 3.13), Node 22.12+.

```sh
cd backend
python -m venv .venv
# Ative o ambiente virtual conforme seu sistema.
python -m pip install -r requirements.lock
python -m pip install --no-deps -e ".[dev]"
# DATABASE_URL: MariaDB de desenvolvimento com credenciais privadas.
alembic upgrade head
python -m app.modules.maturity.seed
uvicorn app.main:app --reload
python -m pytest
ruff check .
```

```sh
cd frontend
npm ci
npm run dev
npm test
npm run build
```

Vite encaminha `/api` à API 8000. Testes de MariaDB exigem `TEST_DATABASE_URL` e `TEST_AUTH_DATABASE_URL` em banco **descartável**, pois verificam downgrade e remoção de tabelas. Nunca use o banco da empresa. `operations/Test-Operations.ps1` usa outro projeto/volume e dados fictícios.

Leia AGENTS.md e docs/ antes de implementar o ROADMAP. Serviços concentram regras; migrations históricas não importam modelos atuais. Não há `create_all` no startup.

## Próximas versões

Papéis de avaliador/leitor, edição/revogação de contas, manutenção da empresa, comparação entre ciclos compatíveis, auditoria completa de edições e anexos. Catálogo oficial de procedimentos por controle e metodologia oficial/N/A precisam ser publicados/revisados. Execução de Awareness, Human Risk, GoPhish e LMS continuam documentados para fases posteriores.

## Contas do time

Após entrar, use **Criar usuário** na página inicial ou **Usuários** na barra superior. Informe nome, e-mail, senha de 12 a 128 caracteres e confirmação. A nova conta já pode entrar, sem encerrar a sessão de quem a criou. Todas as contas têm acesso administrativo à empresa nesta versão, inclusive para criar outras contas; cadastre somente administradores autorizados. Colaboradores em Pessoas e setores continuam separados das contas de login. Não há convite enviado por e-mail.

Com vários administradores, a recuperação pelo console exige o e-mail da conta: `./Recover-Admin.ps1 -Email 'admin@suaempresa.com'`. Backup/restauração inclui todas as contas e credenciais. Não é necessária migration para esta entrega: são utilizadas as tabelas de acesso existentes.

Em **Usuários → Minha senha**, cada administrador troca somente sua própria senha, confirmando a atual e a nova. Senhas incorretas contam para o bloqueio de cinco tentativas por cinco minutos. Após trocar, todas as sessões dessa conta são encerradas e é preciso entrar novamente; as sessões de outros usuários são preservadas. Salve ou descarte outros formulários antes. Recuperação sem a senha atual continua pelo console local.

Framework principal: https://github.com/Vinicitos/sapo_security_awareness. Conteúdo local preservado no commit `16eba6c21e3af87ead9e9ba8c20c3b0d4a46c543`, com licença MIT incluída; não há sincronização automática. Perguntas mantêm texto de origem; traduções são apresentação e não modificam respostas digitadas.

## Acompanhamento operacional

Barra lateral com visão geral, campanhas, cronograma, resultados por tema, comportamentos positivos, risco declarado e regras locais. Registros manuais persistidos com a migração 0008. Consulte [PROGRAM-RECORDS.md](docs/PROGRAM-RECORDS.md) e [SPREADSHEET-V5-MAPPING.md](docs/SPREADSHEET-V5-MAPPING.md).

## Criação de conta no primeiro acesso

A tela inicial oferece criação de conta; **Já tenho uma conta** abre o login. Novas instalações criam o administrador e a empresa. Em empresas existentes, os cadastros aguardam aprovação em **Usuários**. Consulte [FIRST-ACCESS.md](docs/FIRST-ACCESS.md).

## Campanhas de conscientização

Área após o diagnóstico: modelo CSV PT-BR/EN para nome, e-mail, data de entrada e setor; prévia, validação integral e importação atômica. Setores novos criados na confirmação, sem contas de login. Guia: [CAMPAIGN-PARTICIPANTS.md](docs/CAMPAIGN-PARTICIPANTS.md). Criação e execução de campanhas ainda são próximas etapas.

- Painéis de campanhas, índice operacional de risco local versionado, rankings de pessoas/setores, gráficos de barras/linhas e cronograma anual com tarefas/subtarefas: [CAMPAIGN-DASHBOARDS.md](docs/CAMPAIGN-DASHBOARDS.md). GoPhish e LMS permanecem planejados.

Guia de campanhas PT/EN na biblioteca: [AWARENESS-CAMPAIGNS.md](docs/AWARENESS-CAMPAIGNS.md). Demonstração com os cinco exemplos solicitados e resultados aleatórios fictícios; consulte [DEMO.md](docs/DEMO.md).

Campanhas têm página própria e preenchimento de resultados em lote, com exceções individuais e desfazer antes de salvar. Consulte o guia na biblioteca.

## Biblioteca v6 — política e fluxo de campanhas

Adicionados seis documentos (PT-BR/EN), versão policy-campaign-guides-v1: Política de Conscientização e Anexo A — Orientação, recorrência e medidas disciplinares em Políticas; Criar e acompanhar uma campanha: fluxo prático em Campanhas. Dois fluxogramas PNG locais acompanham o guia, com texto alternativo e sequência também descrita no Markdown. Total: 30 documentos. Snapshot oficial preservado; os novos textos são propostas para o framework criadas na aplicação, sujeitas à aprovação da empresa. Anexo distingue orientação, impedimentos e descumprimento confirmado, sem punições por pontuação ou aplicação automática. Referências complementares oficiais NIST e CLT foram consultadas; não há regra disciplinar oficial inventada nem novo fluxo operacional de sanções.

Infraestrutura atual: [MariaDB 11.4](docs/MARIADB.md). Esta versão inicia um banco novo; registros PostgreSQL não são importados. Configure a empresa e o administrador no primeiro acesso.

Resultados de campanhas: resumo por evento, busca e tabela por participante, filtro e exportação CSV; treinamento com Concluiu e Não concluiu. Detalhes e denominadores em [CAMPAIGN-DASHBOARDS.md](docs/CAMPAIGN-DASHBOARDS.md).

Risco: faixas locais para pessoas e setores, tabelas ordenáveis pelos títulos e [guia de pontuação PT/EN](biblioteca/pt-BR/risk-scoring.md). Dados de gráficos e detalhes complementares abrem em janelas com fundo desfocado.

Campanhas podem ser preenchidas por modelo CSV com dados gerais, pessoas cadastradas e medições por tipo, com prévia e aplicação ao rascunho antes de salvar: [CAMPAIGN-SPREADSHEETS.md](docs/CAMPAIGN-SPREADSHEETS.md).
