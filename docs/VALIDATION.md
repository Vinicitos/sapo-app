# Verificação da v1.0.0

7 de outubro de 2026. Escopo de aceite e limites em [V1.md](V1.md).

## Verificações realizadas

- **Backend: 35 testes passaram** no Windows/Python 3.12, incluindo SQLite e PostgreSQL descartável. A mesma suíte passou no container Python 3.13/PostgreSQL com dependências fixadas. Nenhum teste destrutivo usa o banco da empresa.
- Migrations 0001–0006: upgrade/downgrade/upgrade em PostgreSQL e Alembic check sem divergências; Ruff e formatação sem erros.
- Acesso: setup único, login/logout, cookie/expiração, bloqueio de tentativas, proteção de escrita e negação de acesso entre organizações.
- Pessoas: e-mail único/validado, setor da mesma empresa, edição concorrente, inativação, renomear setor e proibição de excluir setor com colaboradores.
- Maturidade: escalas/máximos reais, limites inclusivos/monotônicos, ausência de resposta explícita, revisão/aplicabilidade obrigatórias, proposta desatualizada recusada, agregações verificadas com resultados esperados, completude e política autorizada.
- Resultado: snapshot reproduzível, política posterior não altera resultado encerrado, alteração de integridade detectada, conclusão idempotente, respostas bloqueadas e novo ciclo preservando resultado anterior. Contrato do diagnóstico inclui status/revisão.
- **Frontend: nove testes passaram** com Vitest 5.0.3; TypeScript e Vite compilados no Windows e em Docker. Traduções das 73 perguntas/descrições, valores canônicos, diagnóstico, revisão local e cadastro distinto de login verificados. Mensagens HTTP possuem apresentação em inglês.
- `npm audit`: **zero vulnerabilidades reportadas** após atualizar o executor de testes. Descreve a auditoria nesta data, não uma garantia permanente. Referências do fornecedor: [aviso Vitest](https://github.com/vitest-dev/vitest/security/advisories/GHSA-82fw-gwwq-j7x9) e [guia de migração](https://vitest.dev/guide/migration/).
- `operations/Test-Operations.ps1` passou no Windows em projeto/volume/portas próprios: backup, validação sem ativação, promoção, sessões revogadas, respostas/evidências, ação/prioridade/Markdown, política/resultado e colaborador recuperados. Checksum incorreto recusado; falha de ativação simulada retornou ao banco anterior. A instalação descartável foi removida.
- Recuperação interativa já verificada em conta fictícia: senha sem eco/argumentos, senha anterior recusada, sessões revogadas, dados preservados. A senha do administrador real não foi modificada.
- Navegador, dados fictícios: revisão de critérios, escolha explícita da agregação, aprovação local e conclusão com quatro resultados; interface PT/EN; edição/inativação de colaborador; segundo ciclo com 0/73 respostas e consulta do resultado anterior. Evidências digitadas conservam o idioma original.
- Instalação existente atualizada: PostgreSQL, API e frontend disponíveis em localhost:5174, migration 0006 e Alembic check sem divergências. Backup privado anterior à atualização comparado em banco temporário com o ativo: empresa, administrador, memberships/credenciais, avaliações, respostas, notas e ações preservados. O banco ativo não foi substituído por restauração.

## Complemento: criação de contas (7 de outubro de 2026)

35 testes de regressão do backend passaram; os dois testes novos (SQLite/PostgreSQL) passaram após corrigir a expectativa de status do teste de início da avaliação, que retorna 200. Verificam criação atômica, validação, normalização/e-mail duplicado, senha ausente das respostas, preservação da sessão de quem cadastra, login da nova conta, proteção de escrita, escopo da empresa e rejeição de membership sem papel administrativo. Recuperação com múltiplos administradores exige e-mail. Ruff e checagem de traduções passaram; 11 testes frontend passaram e o build TypeScript/Vite foi concluído.

Instalação Docker descartável: segunda conta fictícia criada pela API e login verificado. No navegador, atalho na página inicial, formulário/lista, PT/EN, preservação do rascunho entre áreas e limpeza do formulário conferidos. Nenhuma conta real foi criada nem senha real alterada. Instalação da empresa atualizada após backup; banco existente preservado e API de usuários confirmada. As tabelas existentes atendem ao cadastro, sem nova migration. Criação de contas administrativas disponível; avaliador/leitor, edição e revogação de contas continuam futuros.

## Complemento: troca da própria senha (7 de outubro de 2026)

41 testes backend passaram em Windows/Python 3.12, incluindo SQLite/PostgreSQL descartável e migrations. Troca exige senha atual, cabeçalho de escrita e sessão vigente; rejeita senha curta/igual, compartilha bloqueio após cinco erros, revoga todas as sessões somente do próprio usuário, rejeita identidade antiga revogada e preserva outras contas/avaliações. 13 testes frontend passaram, TypeScript/Vite compilados e Ruff/traduções sem erros.

Na instalação Docker fictícia, a troca pela API recusou o login antigo, aceitou a senha nova e preservou a sessão de outro administrador e a avaliação com 73 respostas. No navegador, Minha senha em PT/EN e bloqueio por cadastro pendente conferidos; nenhum campo de nova senha foi preenchido pela automação de navegador. A senha real da empresa não foi alterada. A entrega usa credentials/login_sessions existentes, sem nova migration.

## Complemento: CSV e planejamento (7 de outubro de 2026)

45 testes backend passaram em Python 3.12/Windows, incluindo SQLite e PostgreSQL descartável. Prévia CSV não escreve; valida cabeçalho, BOM, aspas/separadores, nome/e-mail, ativo, setores e duplicidades. Confirmação revalida o digest, recusa mudanças desde a prévia, não permite lote com erros nem repetição após importar. Testes cobrem escopo e proteção de escrita. Planos validam período/atividades/avaliação da empresa, exigem atividade para status planejado, preservam referência e usam revisão para rejeitar sobrescrita. Migrations 0001–0007 verificadas com upgrade/downgrade/upgrade e Alembic check. Ruff/formatação e traduções passaram.

15 testes frontend passaram e o build TypeScript/Vite foi concluído. Navegador na instalação fictícia: CSV inválido exibiu erros e bloqueou confirmação; CSV corrigido foi importado; colaborador apareceu na lista. Planejamento completo criado, atividade/data editadas e plano preservado; PT/EN conferidos sem traduzir textos digitados. Imagens SAPO-planejamento.png e SAPO-importacao-csv.png usam somente dados fictícios. Controle nativo de data usado para garantir eventos de alteração durante a automação.

Test-Operations.ps1 passou com a nova migration: colaboradores importados e cronograma recuperados, arquivamento posterior ao backup desfeito pela restauração, snapshots anteriores preservados; checksum incorreto e falha de ativação continuam cobertos. Instalação real atualizada após backup, migration 0007 e APIs saudáveis, sem divergência de esquema. Comparação com o backup em banco temporário confirmou preservação de empresa/usuários/credenciais, setores/colaboradores, avaliações/respostas/notas, ações, políticas e resultados. Não foi importado CSV nem criado plano fictício no banco real.

## Limites de verificação

CI configurado, mas não executado no GitHub nesta sessão. O cliente Starlette emitiu um aviso de depreciação de httpx; não houve falha nos testes. Verificações locais usam Windows e containers Linux; não houve instalação independente em macOS.

A política é aprovada pela empresa na interface. O agente só aprovou políticas da instalação fictícia, sem atribuir aprovação oficial à fonte. Biblioteca e catálogo mantêm fonte/commit/licença; procedimentos específicos por controle, N/A, papéis adicionais e integrações permanecem fora da v1.

O pacote exclui `.env`, backups, bancos locais, planilha original e caches. Dados/credenciais da instalação permanecem somente no ambiente privado.

## Demonstração e pilares · 8 de outubro de 2026

Seed optativo com instalação dedicada: conta com senha gerada, 73 respostas, quatro observações, três ações, três setores/colaboradores e um programa planejado. Sem aprovação automática de política. Verificados login e registros pela API da demonstração, início Docker saudável e repetição do seed preservando dados. Os testes cobrem preenchimento, preservação de edição/senha, idempotência e recusa de instalação real/flag ausente em SQLite e PostgreSQL. Ruff e formatação verificados. Nenhuma migration ou alteração de interface foi necessária. Documento ASSESSMENT-PILLARS.md diferencia o escopo entregue das frentes futuras.

## Registros operacionais e navegação lateral · 8 de outubro de 2026

Migração 0008, registros de campanhas/cronograma/proatividade/risco declarado/resultados por tema/regras; 51 casos backend cobertos, 17 frontend, compilação, Ruff, Alembic e operações de backup/restauração verificados. Evidência de inspeção de uso em [UI-UX-VALIDATION.md](UI-UX-VALIDATION.md). A instalação real foi atualizada após backup, com comparação dos dados preservados.


## 9 de outubro de 2026 — painéis de campanhas

- Backend: 44 testes de autenticação/operações/indicadores passaram, incluindo fixtures SQLite e PostgreSQL descartável para o fluxo completo. Mais 5 testes de API/integração PostgreSQL/biblioteca passaram. Teste legado de listagem de organizações explicita agora o perfil operacional anterior; essa rota continua pausada no produto maturidade primeiro.
- Frontend: 31 testes em 9 arquivos passaram, incluindo PT/EN, navegação contextual, tabelas acessíveis e lacunas no gráfico. Build TypeScript/Vite e imagens Docker passaram.
- Interface real na instalação descartável `sapo_ui_checks`: importação com prévia e confirmação abre automaticamente Visão geral e libera os cinco subitens; cadastro de phishing e treinamento atualiza taxas/contagens/rankings; risco vazio continua Sem medição, depois mostra 50/100 para dois perfis opostos completos.
- Cronograma: atividade, tarefa e subtarefa gravadas pela interface. Rascunho permanece ao visitar biblioteca; sair fica bloqueado; subitens de campanhas ficam ocultos na biblioteca.
- Desktop e celular 390×844: navegação compacta, gráficos empilhados, tabelas com rolagem própria e sem transbordamento horizontal do documento. Formulários substituem os indicadores enquanto abertos; título recebe foco. Estado ativo da navegação tem contraste e barra lateral pode rolar.
- Barras têm linha-base alinhada mesmo com rótulos em mais de uma linha. Duas campanhas fictícias confirmaram linhas com taxas distintas. Screenshot `outputs/SAPO-painel-campanhas.png` contém somente dados de teste.
- Sem nova migration: eventos e tarefas são extensões JSON backward-compatible. Arquivamento, campanha planejada e ausência de resultados não contam como comportamentos negativos. Escopo, eventos que exigem envio, revisões concorrentes, filtro de ano e campos históricos foram verificados.
- Backup antes da atualização: `sapo-20261009-090949-3e092c22.dump` e manifesto, fora do pacote público. Exemplos usados somente no banco descartável, nunca no banco da empresa.
- Limites: registros e medições manuais; sem disparo de e-mail, publicação de curso ou sincronização externa. Índice de risco é regra local explícita, sem faixas oficiais. Build mantém aviso de tamanho de bundle; TestClient mantém aviso de depreciação existente, sem falhas nos testes.


## 9 de outubro de 2026 — guia e exemplos de campanhas

Biblioteca `library-v4`, 24 documentos: categoria Campanhas recebe um guia PT/EN `campaign-guides-v1`, com SHA-256, links internos e origem application, sem commit oficial atribuído. Guia explica objetivos, público, cronograma, medições, denominadores, risco local e fechamento do ciclo; referência complementar NIST SP 800-50 Rev. 1.

Nove testes direcionados passaram, incluindo seed SQLite/PostgreSQL, proteção contra instalação real, idempotência, preservação de edições e leitura/integridade/links dos 24 documentos. Ruff passou; imagens Docker atualizadas. Backend e demonstração saudáveis.

Na demonstração, os cinco exemplos foram cadastrados com três participantes fictícios cada e resultados pseudorrandômicos persistidos. Duas campanhas anteriores foram preservadas, totalizando sete. Interface confirmou todos os títulos, leitura do guia na categoria Campanhas e troca PT/EN. Screenshot `outputs/SAPO-campanhas-exemplos.png` contém exclusivamente demonstração.

Backup da demonstração antes da ampliação: `sapo-20261009-094015-355faf86.dump`, com manifesto/checksum. A atualização da instalação principal apenas disponibiliza o guia; não executa seed de demonstração nem altera avaliações/campanhas da empresa.

## 9 de outubro de 2026 — página de campanha e preenchimento em lote

- Cada campanha de phishing/treinamento tem página própria, link direto e retorno à lista. Criação e salvamento permanecem nessa página; os gráficos ficam nos painéis. Reabrir um link salvo funciona sem depender do filtro de ano.
- Resultados em lote: Sim, Não ou Sem medição para participantes selecionados; todos ou apenas valores ausentes; atalhos para envio/conclusão e desfazer último lote. Exceções individuais preservadas ao preencher somente campos sem medição. Eventos incompatíveis recusam o lote inteiro, sem corrigir outras medições silenciosamente.
- Interface validada em instalação PostgreSQL descartável: phishing e treinamento criados, salvos e reabertos; exceção individual persistida; lote incompatível recusado; desfazer e retomada de rascunho conferidos. Navegação contextual ativa e página sem gráficos de visão geral.
- PT/EN e celular 390×844 conferidos: formulário empilhado, menu compacto e documento sem overflow horizontal (scrollWidth 375, innerWidth 390). Orientação de participantes específica para cada tipo de campanha.
- 34 testes frontend em 9 arquivos e build TypeScript/Vite passaram; 3 testes de biblioteca passaram. Biblioteca library-v5, guias campaign-guides-v2, hashes e links íntegros. Não houve alteração do esquema ou dos serviços de cálculo.
- Instalação principal e demonstração atualizadas e saudáveis. Dados fictícios desta validação restritos à instalação descartável. Captura: outputs/SAPO-campanha-preenchimento-lote.png.
- Revisão funcional pelo agente, sem pesquisa com usuários externos. Avisos existentes de tamanho do bundle e depreciação do TestClient permanecem sem falhas nos testes.

## 9 de outubro de 2026 — política, anexo e fluxo de campanha

Biblioteca library-v6 com 30 documentos. Seis guias PT/EN acrescentados em Políticas e Campanhas, versão policy-campaign-guides-v1, e dois fluxogramas PNG locais. Conteúdo identificado como proposta para o framework, separado do snapshot publicado, com exemplos adaptáveis e decisões disciplinares humanas. Não há mudança nos cálculos, questionário ou dados privados.

35 testes frontend e 3 testes de biblioteca passaram, incluindo hashes, categorias, traduções, links, PNGs e rejeição de imagens externas/não enumeradas. Ruff e build TypeScript/Vite/Docker passaram. Conferência visual dos dois fluxogramas e da biblioteca real: imagem carregada em 1600px, links política/anexo/fluxo e troca PT/EN funcionam. Matrizes do anexo renderizadas em três tabelas. Instalação e demonstração saudáveis; pacote atualizado sem credenciais ou dados pessoais. Captura de UI: outputs/SAPO-biblioteca-fluxo-campanha.png. Imagens: outputs/SAPO-fluxo-campanha-pt.png e -en.png. Revisão pelo agente, sem pesquisa com usuários externos.

## 18 de outubro de 2026 — infraestrutura MariaDB

A instalação passa a usar MariaDB 11.4 / PyMySQL, volume mariadb_data, InnoDB, utf8mb4_bin e UTC, sem importação dos registros PostgreSQL anteriores, conforme solicitação. Banco novo em http://localhost:5174 aguarda criação da empresa e administrador. Demonstração separada também usa MariaDB. Metadados e migrations conferidos com alembic check sem divergências; catálogo com 73 perguntas preservado. Políticas, biblioteca, cálculos e frontend não foram alterados.

As revisões 0003/0004 e downgrades 0007–0010 foram adaptados para criação limpa no MariaDB: id fixo sem AUTO_INCREMENT, snapshot Markdown em LONGTEXT e remoção de tabelas com seus índices de FK. Datas UTC são normalizadas e retornam com fuso na API. Instaladores Windows/Linux, configuração de exemplo, CI, documentação e scripts de backup/restauração foram atualizados.

Teste operacional completo em instalação descartável passou: cadastro, avaliação, pessoas/CSV, planejamento, campanha, backup SQL/manifesto 2, validação isolada, ativação, invalidação de sessões, restauração de respostas/evidências/resultado/ações/documentos, rejeição de corrupção e rollback após falha simulada. O teste considera também as ações automáticas geradas após completar a avaliação. Ruff e análise sintática dos scripts PowerShell passaram. Nenhum exemplo foi inserido no banco principal.

Resultado final: 70 testes backend passaram em Linux/Python 3.13.16, com MariaDB real para os testes de integração e sem casos ignorados. Incluídos upgrade/downgrade completo, progresso preservado, autenticação/recuperação, escopo entre empresas, conflitos de revisão, resultado imutável, ações/evolução, participantes, campanhas, indicadores, cronograma, seeds isolados e biblioteca. A única advertência é a depreciação já existente do TestClient/httpx. A execução Windows parcial foi substituída pela execução completa na imagem distribuída, evitando a lentidão do compartilhamento de arquivos. O teste operacional completo de backup/restauração também passou. Documentação operacional atualizada em MARIADB.md; registros anteriores deste arquivo permanecem como histórico da infraestrutura anterior.

## 26 de novembro de 2026 — documentação do programa

Biblioteca library-v7: 42 documentos, 21 por idioma. Incluídos 12 Markdown, versão program-guides-v1, sobre planejamento anual, phishing educativo, treinamentos, indicadores e cobertura, interpretação do índice operacional e revisão do programa. Campanhas tem cinco guias por idioma e Indicadores três. Os 30 registros anteriores e seus hashes foram preservados por verificação explícita.

Sete testes direcionados de biblioteca e indicadores passaram: leitura/integridade/origem dos 42 documentos, traduções e categorias, links locais, imagens existentes e regras de cobertura/risco. Ruff passou. Os links dos 12 guias independentes e do índice DOCUMENTATION.md também foram conferidos. Não houve alteração de funcionalidades, regras de cálculo, esquema ou dados de usuário. A revisão desta entrega é editorial e por API, sem nova auditoria visual ou repetição da suíte completa de autenticação/MariaDB. O repositório privado foi consultado pela conexão GitHub; não houve commit ou publicação remota.

## Revisão de interação · 4 de dezembro de 2026

38 testes frontend passaram; build TypeScript/Vite concluído. Quatro testes de integração direcionados passaram em SQLite e MariaDB descartável, incluindo upgrade/check/downgrade de migrations, bloqueio antes do questionário, validação e rollback do ciclo conjunto, conflito, duplicidade, escopo e preservação do resultado inicial. Ruff e apresentação em inglês das mensagens de API conferidos.

Na demonstração, navegador em PT/EN: listas de tarefas e campanhas, edição em janela com fundo desfocado, licença com Escape e retorno de foco, biblioteca em largura de celular sem rolagem horizontal da página. Duas questões fictícias foram registradas como um único R3, conferido no gráfico e no histórico. A migration 0012 foi aplicada na demonstração após backup privado; dados anteriores preservados. Não houve atualização de uma instalação real nesta entrega.

Limites: revisão interna, sem entrevistas ou teste com participantes externos; sem certificação de acessibilidade ou execução em todos os navegadores. A verificação não reexecutou a suíte completa de operações de backup/restauração. O build ainda informa um pacote JavaScript acima de 500 kB. Não foi feita atualização geral de dependências.

## Nomes simulados da demo · 4 de dezembro de 2026

Atualizados os três nomes genéricos de participantes e o nome da conta administrativa somente na instalação marcada como demonstração. Nomes correspondentes nos registros demonstrativos de participação foram atualizados; respostas, resultados, credenciais e medições preservados. O seed usa os mesmos nomes para novas demonstrações. Quatro testes direcionados passaram em SQLite/MariaDB descartável, cobrindo idempotência, nomes editados, snapshots e recusa em instalação real ou sem flag. Ruff passou.

A revisão de usabilidade reproduziu no navegador o bloqueio causado por Voltar com editor de tarefa aberto e o descarte de rascunho de campanha sem confirmação. São achados pendentes de correção, não validações aprovadas. Outros pontos foram identificados por inspeção dos fluxos e código. Nenhuma alteração de avaliação ou campanha foi persistida durante essa auditoria.


## Correções da auditoria · 4 de dezembro de 2026

39 testes frontend passaram e TypeScript/Vite compilados. Dez verificações direcionadas de backend passaram entre SQLite e MariaDB descartável: fases do assessment, reavaliação imutável, campanhas, edição/importação de participantes e diretório de colaboradores. Incluem isolamento, proteção de escrita, concorrência, data inválida e e-mail duplicado (409 com rollback). Ruff e traduções das mensagens de API passaram.

Navegador na demonstração: Voltar suspende janela e libera a área; Avançar recupera o rascunho digitado; filtro de tarefa permanece após recarregar; salvar participante retorna à lista sem trocar a área; campanha filtra um setor e adiciona somente seu participante; cancelar descarte preserva título, confirmar retorna à lista; comparação Inicial/Atual muda nota, domínios e data; instrução de recuperação em PT/EN. Uma avaliação de interface descartável comprovou a revisão antes do envio e o retorno à edição ao cancelar. Não foi reenviada nem modificada a avaliação concluída da demo. O teste de participante salvou os mesmos valores existentes, apenas avançando sua revisão.

Demo atualizada com backup anterior; sem reset, migration nova ou alteração de credenciais. Verificações em um navegador, sem pesquisa com usuários externos, benchmark com mil participantes ou reexecução da suíte completa de operações de restauração.


## Tabela de ações e campanhas recolhidas · 4 de dezembro de 2026

41 testes frontend passaram, incluindo identificação de phishing/treinamento por ícone e texto em lista/cartões nos dois idiomas. TypeScript/Vite compilados. Navegador da demo: tabela de tarefas em tela ampla, abertura da edição, identificação dos dois tipos nas duas visualizações, formulário de campanha inicialmente recolhido, abertura por clique e teclado, remoção do título Editar registro e caixa legível em largura de celular. A tradução da caixa em inglês foi conferida. Nenhuma alteração em dados, regras, API ou banco; backend não foi retestado nesta alteração visual.

## Biblioteca independente e referências de maturidade — 04/12/2026

- `library-v8`: 46 documentos (23 PT-BR e 23 EN), incluindo questionários e guias de pontuação em Avaliação de maturidade; preservados os 42 documentos anteriores.
- Pasta `biblioteca/` com índice bilíngue por categoria, Markdown, três imagens, licença e manifesto com hashes da fonte e da cópia de leitura. Não exige execução do SAPO.
- `python operations/Sync-Library.py`: exportação concluída, hashes das fontes e todos os links locais conferidos.
- Docker da demonstração: `python -m pytest tests/test_framework_library.py -q` — 3 testes passaram. Ruff dos arquivos Python alterados: passou.
- API conferida pelo endereço do frontend `localhost:5175`: índice com 46 documentos e guia de pontuação integral disponível. Backend da demonstração atualizado sem recriar banco.
- Não houve publicação no GitHub nem revisão visual adicional nesta entrega. A tentativa de testes na venv local foi interrompida sem resultado; a suíte específica passou no container.

## Resultados detalhados de campanhas — 04/12/2026

- Phishing: resumo com destinatários e dez eventos, tabela por pessoa, filtro de evento, busca e CSV filtrado. Treinamento: Concluiu e Não concluiu, sem converter resultados ausentes em ausência.
- Campos opcionais no JSON das participações; entrega antiga (`sent`) preservada como entrega confirmada. Validação de entrega/falha, macro/anexo e interação para informar dados. Sem alteração de esquema ou fórmula de risco.
- Frontend: 44 testes passaram; build de produção passou. Backend: 5 testes de indicadores passaram; Ruff dos arquivos alterados passou.
- MariaDB da demonstração: criação, leitura e atualização dos novos eventos e snapshot de e-mail verificadas em transação externa revertida; nenhum registro de teste mantido.
- Navegador: phishing e treinamento conferidos; filtro de cliques reduziu 3 para 2 participantes. CSV baixado e conferido com três participantes e colunas novas. Largura da página 1265 px = conteúdo 1265 px; tabela rola internamente (953 px / conteúdo 1350 px).
- Demonstração atualizada em localhost:5175, sem reset do banco. Não houve publicação no GitHub, teste visual em celular ou integração de envio/importação automática de eventos.

## Catálogo de indicadores — 08/12/2026

- Biblioteca `library-v9`: 48 documentos, 24 por idioma. Catálogos PT/EN em Indicadores, com 48 indicadores por versão e identificação de medidas atuais, deriváveis e dependentes de nova coleta.
- Preservados os 46 documentos anteriores e seus hashes. A exportação `operations/Sync-Library.py` verificou hashes e todos os links locais da biblioteca independente.
- Conferidos os 48 IDs correspondentes entre idiomas, estrutura das tabelas, links dos guias e exemplos numéricos: corte estrito acima de 50%, cobertura e diferenças em pontos percentuais.
- Fórmulas atuais revisadas contra `campaign_services.py`, `records.py`, `MaturityHome.tsx` e o guia de pontuação. Tempo de reporte não foi inferido de datas ou valores Sim/Não; medidas de conhecimento não foram tratadas como funcionalidades entregues.
- Container de teste da demonstração: `python -m pytest tests/test_framework_library.py -q` — 3 testes passaram. Ruff dos dois arquivos Python alterados passou.
- Backend da demonstração atualizado e saudável, sem migrações ou escrita nos registros da empresa. API pelo frontend `localhost:5175` confirmou edição, total e conteúdo integral dos dois catálogos na categoria Indicadores.
- Entrega documental: não adiciona cálculos aos painéis, coleta de horários, testes de conhecimento ou novas regras de pontuação. Não houve publicação no GitHub, revisão visual em navegador ou reexecução das suítes de negócio sem alterações.

## Risco por pessoas e setores e janelas de detalhes — 08/12/2026

- Fórmula `sapo-operational-risk-v1` preservada. Faixas locais `sapo-operational-risk-bands-v1`: baixo <30, médio de 30 a <60, alto de 60 a 100; pontuação ausente permanece sem faixa.
- Setores usam média simples das pontuações conhecidas das pessoas no setor atual. Pessoas sem pontuação não entram na média. A coluna Cobertura foi substituída por Risco, com pontuação separada e distribuição por faixas.
- Tabelas ordenáveis pelos cabeçalhos: nome, setor, taxas, pontuação e risco; setores também por quantidade de pessoas. Ausência de pontuação fica no final em ambas as direções; ordenação usa o idioma da interface.
- Todas as ocorrências nativas de details/summary nas telas React foram substituídas pelo componente Popup, que usa Modal, dialog e backdrop desfocado. Menus e categorias de navegação mantêm a hierarquia existente. Fechar a janela de informações preserva o estado controlado do rascunho; descartar continua explícito.
- Biblioteca `library-v10`: 50 documentos, 25 por idioma. Guias novos `pt-risk-scoring` e `en-risk-scoring`, versão `risk-guides-v1`, em Indicadores; 48 entradas anteriores preservadas. Pasta biblioteca exportada com links e hashes conferidos.
- Frontend: 48 testes passaram. Backend: 16 testes de indicadores e biblioteca passaram; Ruff dos arquivos Python alterados passou. Build Docker de backend/frontend concluído; demonstração atualizada sem reset ou alteração de esquema.
- Chrome: painel de risco com pessoas e setores classificado, clique em Nome ordenou Ana/Bruno/Camila; dados de gráfico abriram em janela com fundo desfocado e fecharam por Escape. Rascunho novo de campanha foi preservado após fechar/reabrir a janela e descartado sem salvar. Detalhes das respostas abriram em janela. Guias PT/EN acessíveis na biblioteca. Página sem transbordamento horizontal (1801 px de largura e conteúdo).
- Não houve publicação no GitHub, teste visual em celular ou alteração nos dados de campanhas existentes. O rascunho de teste não foi salvo.

## Refinamento visual dos gráficos e risco — 08/12/2026

- Dados de gráficos de campanhas agora abrem pelo símbolo ↗ no canto superior direito, com nome acessível e tooltip PT/EN. Removido o texto explicativo abaixo da legenda. Navegador confirmou apenas o símbolo visível e abertura da janela de dados.
- Legenda de faixas compactada à direita (até 300 px); cartão do índice usa verde, amarelo, vermelho ou neutro conforme a classificação já calculada. Layout empilha em telas estreitas.
- Frontend: 48 testes passaram e build de produção passou. Demonstração atualizada. Chrome confirmou a organização em Médio, cartão amarelo, legenda de 300 px e cartão principal de 1148 px. Nenhum cálculo ou registro alterado.
- Não houve publicação no GitHub nem teste visual adicional em celular.

## Modelos e importação de campanhas; cartões da visão geral — 08/12/2026

- Informações da campanha oferece modelos CSV UTF-8 de phishing e treinamento com oito metadados no topo e pessoas cadastradas na seção Participantes e medições. Pessoas ativas e participantes já selecionados são incluídos; dados do rascunho são preservados no modelo.
- Importação com prévia somente leitura: autenticação/empresa, maturidade e público cadastrado, UTF-8, 1 MB, 1.000 linhas, cabeçalhos, e-mails, duplicatas, datas, status e eventos. Aplicar substitui campos/participantes apenas no rascunho; Salvar continua usando RecordWrite/save_record com revisão otimista.
- Valores vazios permanecem Sem medição. Nome/setor de referência não atualizam cadastro. Fórmulas/macros não são executadas; textos exportados com prefixos de fórmula recebem proteção.
- Visão geral: Total de campanhas não arquivadas, Média de cliques no phishing, Média de e-mails reportados e Média de treinamentos concluídos. Taxas consolidadas ponderadas pelos resultados conhecidos de campanhas Em andamento ou Concluídas no período, sem média simples entre campanhas.
- Frontend: 50 testes passaram. Backend: 26 testes de CSV, indicadores e biblioteca passaram. Ruff dos arquivos Python alterados passou. Builds Docker concluídos sem novas dependências ou alteração de esquema.
- Navegador: controle de download visível e CSV de phishing efetivamente baixado e conferido, com oito metadados, três pessoas cadastradas e dez eventos. A automação não capturou eventos de download nem concluiu o seletor de upload; duas chamadas foram interrompidas por expiração da ferramenta. Não declarar o fluxo visual completo de importação como validado.
- API e MariaDB: o arquivo realmente baixado foi usado na prévia autenticada e na gravação de phishing; treinamento foi validado com conclusões verdadeira/falsa/ausente; escopo de outra empresa recusado. Prévia manteve a contagem de registros. Transação externa revertida e ausência do registro de teste confirmada. Nenhuma campanha existente foi alterada.
- Guia operacional PT/EN: docs/CAMPAIGN-SPREADSHEETS.md. Demonstração atualizada; não houve publicação no GitHub nem validação visual em celular.

## Preparação da publicação pública — 14/12/2026

- Destino escolhido: `Vinicitos/sapo-app`, repositório novo para a aplicação; o repositório do framework permanece separado.
- Conferidos os arquivos selecionados: sem correspondências com senhas das instalações, padrões de chaves privadas/tokens ou e-mails pessoais. `.env`, backups, bancos, planilhas originais e dependências geradas ficam fora do commit.
- Atributos do Git preservam os bytes dos documentos com hashes publicados e mantêm finais de linha LF nos demais arquivos de texto, incluindo scripts Linux.
- Biblioteca independente: 50 documentos exportados, com hashes e links locais conferidos. Ruff do backend passou. Frontend: 50 testes passaram e build TypeScript/Vite concluído. Backend: 14 testes de biblioteca, política e pontuação passaram.
- O build informa pacote JavaScript acima de 500 kB; o teste backend informa aviso de descontinuação do cliente HTTP de testes. Não impediram a conclusão das verificações.
- Esta conferência de publicação não reexecutou testes de migração/restauração, a suíte completa MariaDB ou validação visual. Não alterou dados ou credenciais da instalação.
