# Arquitetura

## Escopo atual: maturidade primeiro

A categoria Avaliação de maturidade reúne o questionário e as subcategorias Resultados, Plano de ação e Evolução. A biblioteca também está ativa. As demais áreas estão pausadas, com dados preservados. Leia [MATURITY-FIRST.md](MATURITY-FIRST.md) antes de usar os registros das entregas anteriores.

Awareness inicia com ProgramPlan e cronograma validado em JSON, com API privada e revisão concorrente. Planejamento não executa campanhas ou mede indicadores; objetivos/metas são definidos pela empresa. Importação CSV em Users tem validação de prévia e confirmação que revalida o estado atual e grava o lote atomicamente. Documentação detalhada em PLANNING.md e CSV-IMPORT.md.
Monólito modular: React/TypeScript → /api/v1 → FastAPI → serviços de domínio → SQLAlchemy → MariaDB. Alembic controla evolução do banco. Docker Compose oferece banco, migration, API e frontend com proxy de mesma origem.
Distribuição principal autohospedada para uma empresa: dados e operação no computador/servidor da organização. Não exige um serviço central SAPO nem consulta ao GitHub para preencher avaliações ou ler a biblioteca.

Framework Library entrega snapshots versionados dos documentos públicos por endpoints somente de leitura, independentes do banco da empresa. React Markdown com GFM apresenta tabelas, links internos e assets locais; HTML embutido e imagens remotas não são executados/carregados. Não existe leitura de caminho arbitrário nem atualização automática da fonte.

Organização de cada módulo: models, schemas, router, services e repositories quando houver necessidade real. Organizations possui leitura restrita à empresa configurada; Auth controla setup e sessões. Maturity possui services, schemas e rotas para catálogo, avaliações, respostas/observações e envio para revisão. Users/Departments possuem models, schemas, services e rotas para setores/colaboradores e contas administrativas.

GET/POST /organizations/{organization_id}/users exigem administrador da empresa instalada e o cabeçalho de escrita no POST. A criação persiste User, Credential com scrypt e Membership admin em uma transação; conflitos de e-mail retornam 409 sem registros parciais. A resposta inclui somente id/nome/e-mail/papel, nunca senha/hash. Criar outra conta não emite sessão nem altera o cookie do administrador atual. Listagem filtra empresa, papel admin e existência de credential. O cadastro público cria uma solicitação sem acesso aos dados; um administrador da empresa instalada aprova ou recusa em Usuários. Não cria outra empresa.

SQLAlchemy síncrono com endpoints síncronos e sessão por requisição. Configuração por ambiente. Health live verifica processo; ready verifica conexão, sem revelar credenciais. Transações de escrita deverão ter limites explícitos, rollback em erro e validação de invariantes.

## Acesso local
Uma empresa é vinculada à instalação singleton (id=1). Setup cria empresa, usuário, credential, membership admin e sessão na mesma transação. A chave única bloqueia cadastros concorrentes; o endpoint fecha após configuração. O seed não cria empresa de demonstração.

Login usa scrypt (N=32768,r=8,p=3), salt aleatório e comparação constante. Credenciais têm contagem de falhas e bloqueio temporário persistidos; MariaDB serializa tentativas na credential. Sessões aleatórias são armazenadas como SHA-256, expiram em oito horas e são revogadas no logout. Cookie HttpOnly, SameSite Strict, path /api; COOKIE_SECURE habilita Secure para HTTPS. A API não habilita CORS, e mutações exigem X-SAPO-Request:1 contra formulários de outra origem.

POST /auth/password exige sessão, cabeçalho de escrita e confirmação da senha atual. A credential é travada e a sessão revalidada dentro da transação para rejeitar requisições cuja sessão foi revogada enquanto aguardavam. Erros de senha atual compartilham o contador/bloqueio do login. A nova senha (12–128 caracteres e diferente da atual) recebe novo salt; somente sessões do próprio user_id são removidas, sem emitir outra. Cookie é removido e o usuário entra novamente. A interface confirma a nova senha, preserva rascunhos e bloqueia troca enquanto outros formulários estão sujos. Nenhum segredo é devolvido/logado e não há endpoint público de reset.

Rotas privadas exigem sessão e membership admin da empresa configurada. IDs enviados no caminho são conferidos com esse vínculo; a listagem retorna somente essa empresa. SAPO_LOCAL_PROTOTYPE não concede acesso. Leitura da biblioteca pública e healthchecks permanecem independentes de login. Respostas privadas usam Cache-Control:no-store.

POST /maturity/start trava a linha da instalação no MariaDB e retoma a avaliação mais recente, ou cria o primeiro rascunho. Avaliações antigas permanecem no banco; o produto não oferece múltiplos clientes. POST /maturity/new-cycle/{previous_id} exige que o último ciclo esteja concluído e impede duplicação concorrente.

Salvamento usa revision com UPDATE condicional, lote atômico e 409 para revisão desatualizada. awaiting_review bloqueia edição; completed preserva o resultado com política local aprovada. Catálogo reference não é metodologia publicada.

## Idiomas
Um seletor PT/EN controla menus, formulários, mensagens, leitor e questionário, persistido no navegador. As 73 traduções usam códigos estáveis e incluem descrições; fonte da planilha e valores persistidos permanecem em português. Textos do usuário são preservados. Documentos oficiais continuam com sua própria versão PT/EN e licença; nenhuma tradução do questionário aprova a metodologia. Views de biblioteca e avaliação permanecem montadas ao alternar área, preservando o rascunho.

## Integrações futuras
Adaptadores GoPhish e LMS ficam fora de Maturity. Tokens apenas no backend, eventos idempotentes, retentativas com limites, mapeamento de IDs externos e auditoria. Nenhum código GoPhish/Moodle incorporado ao backend; nenhum envio ou campanha nesta fase.

## Testes e operação
Unidade para cálculo; contrato HTTP para rotas; integração em MariaDB para constraints e migrations. CI verifica ambos os aplicativos e upgrade/downgrade. SQLite é somente conveniência de teste rápido. Lock de dependências frontend versionado; backend fixa dependências em requirements.lock, incluindo marcadores específicos de Windows.
## Operação e revisão

Scripts PowerShell coordenam backup/restauração usando o cliente MariaDB 11.4 do container. Dump binário é copiado por Docker, sem redirecionamento de bytes pelo PowerShell. Restore importa em banco novo, valida migrations e sessões via `app.operations`, promove por atualização atômica do `.env` e preserva o banco anterior. Recuperação administrativa usa console local e transação, sem rota pública de reset.

Diagnóstico e ações permanecem no módulo Maturity. Regras descritivas e cálculo candidato ficam em `policy.py`; routers autorizam/coordenam, `actions.py` aplica escopo, valida snapshots e controla revisões. O leitor de material vinculado recebe somente Markdown empacotado e preservado, com HTML ignorado e imagens externas bloqueadas. results.py transforma a proposta em uma política imutável somente após aprovação explícita da empresa, calcula e preserva resultados; a proposta não é uma publicação oficial.

## Acompanhamento operacional

Barra lateral com visão geral, campanhas, cronograma, resultados por tema, comportamentos positivos, risco declarado e regras locais. Registros manuais persistidos com a migração 0008. Consulte [PROGRAM-RECORDS.md](PROGRAM-RECORDS.md) e [SPREADSHEET-V5-MAPPING.md](SPREADSHEET-V5-MAPPING.md).

## Criação de conta no primeiro acesso

A tela inicial oferece criação de conta; **Já tenho uma conta** abre o login. Novas instalações criam o administrador e a empresa. Em empresas existentes, os cadastros aguardam aprovação em **Usuários**. Consulte [FIRST-ACCESS.md](FIRST-ACCESS.md).


`maturity.evolution` gera sugestões versionadas na transação de envio e registra reavaliações após tarefas concluídas. O cálculo comparativo reaproveita `results.calculate` com a política imutável. Gráfico SVG local, acessível, sem dependência externa. Ver MATURITY-FIRST.md e DATABASE.md.


## Ampliação ativa: campanhas de conscientização

Importação do público após maturidade completa; Visão geral, Risco operacional, Cronograma anual, Phishing e Treinamento. Registros manuais em `program_records.data`, eventos nullable e tarefas/subtarefas validadas, sem nova migration. Regras, denominadores e acesso: [CAMPAIGN-DASHBOARDS.md](CAMPAIGN-DASHBOARDS.md). Integrações externas e demais módulos continuam planejados/pausados.
