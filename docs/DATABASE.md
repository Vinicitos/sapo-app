# Banco de dados

Infraestrutura atual: MariaDB 11.4, InnoDB, utf8mb4 e UTC. A troca usa banco novo e cadeia 0001–0011 adaptada para esse motor, sem transferência de dados PostgreSQL. Leia [MARIADB.md](MARIADB.md).
Migration 0007 acrescenta program_plans: empresa indexada, avaliação opcional, título, objetivos, público, temas, responsável, indicadores, período, status, cronograma JSON e revisão. API valida empresa da avaliação, períodos/datas e estrutura de cada atividade; plano planejado exige cronograma. Escrita usa comparação de revisão e arquivamento preserva registros. Downgrade 0007 remove apenas essa tabela, destinado a bancos de teste descartáveis. Importação CSV utiliza employees/departments existentes, sem tabelas intermediárias.
Migration 0001 cria organizations, users, memberships, departments, frameworks, domains, questions, assessments e answers.

## Relações atuais
- Organization 1:N Department e Assessment; N:N User por Membership.
- Framework (nome, versão únicos) 1:N Domain 1:N Question.
- Assessment pertence a Organization e Framework; 1:N Answer.
- Answer é única por avaliação/pergunta; peso de pergunta deve ser positivo.

Usuário é identidade de login; membership define papel por empresa. Login permanece independente do setor; employees contém os registros de colaboradores.

A criação de contas administrativas adicionais reutiliza users/credentials/memberships, sem nova migration. E-mail normalizado é globalmente único. As três linhas são gravadas atomicamente; senha nunca é armazenada em claro. A empresa vem do caminho validado contra a sessão. Backup inclui as contas; recuperação com múltiplos administradores exige selecionar um e-mail.

## Migration 0002
Question recebe code, description, source e response_options (lista JSON sem valores de pontuação). Assessment recebe title e revision. assessment_domain_notes tem chave composta avaliação/domínio e texto. Colunas novas do catálogo são opcionais para preservar linhas anteriores; avaliações novas exigem catálogo com opções completas.
Downgrade 0002 → 0001 preserva respostas e avaliações, mas remove metadados de catálogo, nomes/revisões novos e observações. Fazer backup antes de qualquer downgrade com dados importantes.

## Invariantes
Pergunta da resposta precisa pertencer ao framework da avaliação; a organização precisa corresponder ao escopo autorizado. Framework publicado não pode ser alterado, avaliação encerrada não pode receber escrita. Serviços do protótipo já validam a pergunta no framework e bloqueiam escrita após envio para revisão. Membership admin é exigido pelas rotas privadas; aprovação local e resultado encerrado são snapshots imutáveis na API; publicação oficial permanece futura. Opções não são pontuações.

## Próximas migrations
Control e catálogo oficial de critérios, Evidence (anexos e armazenamento protegido) e AuditEvent. Employee, ActionPlan e snapshots locais já estão entregues. Novos índices/paginação serão incluídos conforme as consultas evoluírem. N/A depende de revisão metodológica.

## Migração
Na pasta backend: `alembic upgrade head`; nova revisão: `alembic revision --autogenerate -m "descrição"`. Revisar todo SQL proposto, inclusive remoções, antes de executar. `alembic downgrade base` remove tabelas e dados: use somente banco de teste descartável. Não use metadata.create_all no ambiente da aplicação.

## Migration 0003
installation: id fixo 1 (CHECK), organization_id único; define a empresa autorizada nesta instalação.
credentials: user_id como PK/FK, password_hash scrypt, failures e locked_until (Unix UTC).
login_sessions: token_hash SHA-256 como PK, user_id indexado e expires_at (Unix UTC). Não armazena token em claro. Expiradas são removidas ao emitir novas sessões.
Downgrade 0003 → 0002 remove configurações de acesso, hashes e sessões; preserva empresa, usuários, memberships e avaliações. Reconfiguração pode conflitar com a empresa já existente. Downgrade é exercício de teste, não procedimento de atualização. Fazer backup antes de qualquer alteração com dados reais.
## Ações locais (migration 0004)

`action_plans` referencia avaliação e pergunta, com unicidade por par. A autorização passa pela organização da avaliação. Armazena título, descrição, responsável, prazo, status, evidência, revisão concorrente e atualização UTC. Resposta/revisão da avaliação e documento (id, commit, SHA-256 e Markdown) são snapshots imutáveis na API; editar o plano não altera esses campos.

Status permitidos: planned, in_progress, done, cancelled. Conclusão exige evidência no serviço. Novos ciclos e resultados aprovados localmente são preservados nas migrations seguintes.

## Migrations 0005 e 0006

local_maturity_policies: empresa/framework, versão/hash, regras JSON congeladas, approved_by e approved_at. Unicidade empresa/framework/hash evita aprovação duplicada. maturity_results: chave avaliação, política, revisão de entrada, inputs/result JSON, digest, completed_by/completed_at. Regras, respostas/notas/evidências e resultado preservados permitem reprodução. SHA-256 detecta mudanças acidentais; não é assinatura contra um administrador do banco capaz de alterar todos os hashes.

0006 acrescenta prioridade low/medium/high às ações existentes (medium por padrão) e employees: empresa, setor, nome, e-mail, ativo e revisão; e-mail único por empresa. API valida vínculo do setor e revisões. Inativação preserva o colaborador. Setores com colaboradores não podem ser excluídos.

Downgrade 0006 remove pessoas/prioridade; downgrade 0005 remove resultados/políticas. São operações destrutivas destinadas aos testes descartáveis, nunca rotina de atualização da empresa.

## Acompanhamento operacional

Barra lateral com visão geral, campanhas, cronograma, resultados por tema, comportamentos positivos, risco declarado e regras locais. Registros manuais persistidos com a migração 0008. Consulte [PROGRAM-RECORDS.md](PROGRAM-RECORDS.md) e [SPREADSHEET-V5-MAPPING.md](SPREADSHEET-V5-MAPPING.md).

## Criação de conta no primeiro acesso

A tela inicial oferece criação de conta; **Já tenho uma conta** abre o login. Novas instalações criam o administrador e a empresa. Em empresas existentes, os cadastros aguardam aprovação em **Usuários**. Consulte [FIRST-ACCESS.md](FIRST-ACCESS.md).


## 0010 — plano automático e evolução

`action_plans.generation` (JSON nullable) preserva versão da sugestão, código da questão e textos PT/EN da geração. Null identifica ações anteriores/manuais. A restrição existente `(assessment_id, question_id)` mantém uma tarefa por questão.

`action_evolutions` guarda id, action_id, action_revision, author_id, previous_value, value, evidence e created_at. Índice em action_id e unicidade `(action_id, action_revision)` impedem repetir a mesma escrita. Consulta sempre passa pela empresa e avaliação autorizadas. Eventos são append-only na API. Não altera Answer, LocalPolicy nem MaturityResult. O cálculo de evolução é uma projeção das respostas originais sobrepostas pelas últimas reavaliações, com a política do resultado preservado.

Upgrade 0009→0010 apenas adiciona coluna nullable/tabela. Downgrade remove estes novos dados, mantendo avaliações e tarefas anteriores; use backup antes de qualquer reversão em produção.


## Ampliação ativa: campanhas de conscientização

Importação do público após maturidade completa; Visão geral, Risco operacional, Cronograma anual, Phishing e Treinamento. Registros manuais em `program_records.data`, eventos nullable e tarefas/subtarefas validadas, sem nova migration. Regras, denominadores e acesso: [CAMPAIGN-DASHBOARDS.md](CAMPAIGN-DASHBOARDS.md). Integrações externas e demais módulos continuam planejados/pausados.
