# Validação de interface e uso · 8 de outubro de 2026

A revisão combinou inspeção visual, navegação real na demonstração e testes de contrato/fluxo. Não foi uma pesquisa com uma amostra de usuários externos.

## Verificações no navegador

- Login com a conta fictícia e abertura da visão geral com dados existentes.
- Navegação lateral em desktop; após a primeira inspeção, campanhas/resultados e administração foram agrupados para reduzir a altura do menu.
- Edição de campanha, mudança para Planejamento e retorno com o título do rascunho preservado. Sair permaneceu bloqueado enquanto havia alterações.
- Salvamento da campanha, feedback Registro salvo e retorno à lista com o novo título. Nenhum dado da instalação real foi alterado nesse fluxo.
- Interface inglesa: títulos, controles, estados e indicadores. A inspeção encontrou rótulos Editar/Concluído sem tradução e eles foram corrigidos; a nova versão foi conferida no navegador.
- Celular em 390 × 844: menu abrir/fechar, navegação, conteúdo legível e cronograma. Largura observada da página 375 px, dentro do viewport de 390 px; tabelas têm rolagem própria.
- Cronograma exibindo atividades do planejamento e marcos adicionais. Na visão geral, ambos aparecem ordenados por data.
- Desktop final: navegação agrupada, logo existente, controles de idioma/saída acessíveis, títulos menores e formulários apresentados somente após ação explícita em planejamento e registros.
- Link de pular para conteúdo, foco visível, navegação com controles nativos, aria-current e aria-expanded. O link de pular para conteúdo foi corrigido para não mudar de área ao focar o conteúdo.

Imagens de evidência: SAPO-visao-geral.png e SAPO-celular.png, na pasta outputs da entrega. O teste utiliza dados fictícios; não copia colaboradores reais.

## Verificações automatizadas

- 17 testes de frontend e compilação de produção, incluindo navegação e PT/EN.
- 51 casos backend cobertos entre a suíte completa e repetição do caso que começou com o banco parado. 50 passaram na primeira execução; o caso de PostgreSQL indisponível foi repetido com sucesso junto aos testes de CSV/seed/registros (8 casos). SQLite e PostgreSQL são verificados.
- Upgrade, downgrade e Alembic check em banco descartável.
- Registros: empresa autorizada, colaborador fora da empresa, duplicados, coerência de eventos, ausência de medição, revisão concorrente e campos obrigatórios.
- Backup/restauração: conclusão de treinamento, snapshot do setor e revisão retornam ao estado salvo. Checksum e rollback de ativação também verificados.

## Limites explícitos

Esta versão registra resultados manuais; não envia campanhas nem aplica testes de conhecimento. Pontuação/classificação de risco e resultados por tema exigem critérios e evidências declarados. Automatizar pesos, instrumentos, bônus e modificadores depende da formalização metodológica descrita em PROGRAM-RECORDS.md. Esses limites estão apresentados junto aos respectivos fluxos.

## Primeiro acesso (8 de outubro de 2026)

Tela sem sessão inicia com criação de conta. Conferidos no navegador: formulário com nome/e-mail/senha/confirmação, alternância **Já tenho uma conta** para login e retorno **Ainda não tenho conta**, e apresentação em PT/EN. Instalação vazia inclui empresa; a instalada informa a necessidade de aprovação. Captura em `outputs/SAPO-primeiro-acesso.png`. Cadastro, aprovação e recusa são exercitados nos testes de contrato com banco descartável, sem criar contas de teste na instalação da empresa.

## Fase de maturidade e Bento Grid (8 de outubro de 2026)

Validado em instalação descartável exclusiva, com conta e dados fictícios, sem modificar respostas da empresa:

- Entrada autenticada abre o ponto de partida de maturidade, com somente três áreas na navegação.
- Questionário incompleto bloqueia a visão geral; uma resposta e evidência foram salvas pelo navegador.
- Evidência em rascunho foi preservada ao abrir a biblioteca e voltar; o rascunho foi então salvo.
- Com 73 respostas fictícias salvas e enviadas, a visão geral foi liberada. Revisão dos critérios, escolha explícita da média de domínios, aprovação e preservação do resultado foram verificadas pelo navegador.
- A pontuação aparece primeiro; detalhes descritivos das respostas ficam recolhidos abaixo, sem confundir contagem com maturidade.
- PT/EN, menu compacto e biblioteca verificados em 390 × 844. Largura do conteúdo igual à largura disponível, sem rolagem horizontal. Viewport temporário restaurado após a conferência.
- 22 testes frontend e build passaram. Dez verificações backend passaram, incluindo percurso com restrição de módulos em SQLite/PostgreSQL, salvamento e biblioteca. Ruff e traduções de erros passaram.

Capturas: `outputs/SAPO-maturidade-bento.png`, `outputs/SAPO-resultado-bento.png` e `outputs/SAPO-resultado-celular.png`. O ambiente descartável foi encerrado após a validação. Isto é uma revisão funcional/visual, não uma pesquisa com usuários reais.

## 8 de outubro — ações e evolução da maturidade

Validação em instalação descartável `sapo-maturity-ui-b519bd5b`, com empresa e evidências fictícias, sem usar a conta real:
- 73 respostas enviadas geraram 51 tarefas, uma por lacuna; nenhuma tarefa para Sim/Completo.
- Tarefa 1.1 apresentada como Criar ou formalizar a política de conscientização; responsável editado e conclusão com evidência.
- Concluir exibiu a própria pergunta com resposta inicial Não. Seleção Completo e evidência persistiram após abrir a biblioteca e voltar ao plano.
- Registro de evolução apresentou histórico Não → Completo. Governança passou de 0,94 para 1,56 na projeção; baseline permaneceu 0,94. Demais domínios inalterados.
- Gráfico de teia e subcategorias Resultados/Plano de ação/Evolução verificados no desktop. SVG com título, descrição dos valores e comparação textual por domínio.
- PT/EN conferidos para navegação, perguntas, tarefas e resultados. Evidências fictícias preservadas no idioma de escrita.
- Celular 390×844, menu compacto, gráfico e comparação sem overflow horizontal (scrollWidth 375, innerWidth 390). Rótulos laterais do gráfico divididos em duas linhas para legibilidade.
- Testes: 22 frontend; 8 backend focados em ações/escopo/seed nos dois bancos; 14 de questionário/biblioteca/política. Aprovação e imutabilidade verificadas separadamente nos dois bancos. Ruff e build aprovados. Migration upgrade/downgrade e Alembic check em PostgreSQL descartável.
- Backup pré-migração criado; comparação com restauração temporária confirmou preservação dos registros reais. Nenhuma restauração foi feita sobre o banco da empresa.

Capturas em outputs: SAPO-evolucao-teia.png e SAPO-evolucao-celular.png. Isto é validação funcional feita pelo agente, não um teste de usabilidade com usuários externos.

## 9 de outubro — painel compacto e perguntas gerais

Conferência na instalação descartável `sapo-maturity-ui-b02f897f`, com 73 respostas e resultado fictício:
- Resultados: gráfico à esquerda e os quatro pilares em grade 2×2 à direita, alinhados na mesma linha no desktop. Nota geral compacta acima.
- Evolução: o gráfico comparativo e os pilares também usam o painel lado a lado; posição dos cards e gráfico conferida no DOM.
- Biblioteca: subitens da maturidade ocultos. Ao clicar na categoria Avaliação de maturidade, subitens reaparecem. Estados de expansão identificados para acessibilidade.
- Gestão Técnica: questões sobre indicadores, automação e gestão de participantes sem KnowBe4/ADSync; redação verificada em PT/EN.
- Celular 390×844: painel se adapta em uma coluna, sem overflow horizontal (scrollWidth 375, innerWidth 390).
- 24 testes frontend e build aprovados. Cinco verificações backend aprovadas, incluindo apresentação neutra, aprovação/preservação de resultado e evolução em SQLite/PostgreSQL. Ruff e traduções aprovados.

A adaptação editorial não altera os 73 códigos/opções, dados respondidos ou políticas/resultado já preservados. Catálogo fonte continua intacto. Captura: `outputs/SAPO-resultados-compactos.png`.

## 9 de outubro — contraste no plano e evolução em linhas

Validação funcional e visual no ambiente descartável `sapo-maturity-ui-6f87c3f9`, com dados fictícios:
- Plano: 51 tarefas agrupadas pelos quatro pilares; 46 a fazer, uma em andamento e quatro concluídas. Cabeçalho de progresso, contadores filtráveis, cartões com cores e texto de status, responsáveis e prazos destacados.
- Busca por código 1.1.1 combinada com Governança e Em andamento retornou apenas a tarefa correspondente. Filtro Concluída exibiu quatro tarefas nos respectivos domínios.
- Evolução: quatro gráficos de linha, escala de 0 a 5, ponto inicial e seis reavaliações reais do ambiente de teste. O eixo horizontal representa a sequência dos registros; as datas ficam disponíveis nos pontos e na tabela expansível.
- Governança passou de 0,94 para 1,56; Pessoas e Cultura de 1,30 para 2,17; Gestão Técnica de 2,43 para 2,57; Métricas e Indicadores de 3,57 para 3,75. Valores iniciais preservados. Apenas concluir tarefa não muda a nota.
- PT/EN conferidos. Em celular 390×844, gráficos em uma coluna e filtros empilhados; sem overflow da página (scrollWidth 375, innerWidth 390).
- 26 testes frontend e build aprovados. Teste de ações/evolução aprovado em SQLite e PostgreSQL, incluindo regressão, pontos intermediários e preservação da avaliação inicial. Ruff e traduções aprovados.

Capturas: `outputs/SAPO-plano-acoes-contraste.png`, `outputs/SAPO-evolucao-linhas.png` e `outputs/SAPO-acoes-celular.png`. Revisão feita pelo agente, sem pesquisa com usuários externos. Nenhuma alteração de esquema ou inserção de dados fictícios na instalação real.

## 9 de outubro — biblioteca em duas categorias

- Comece aqui / Start here reúne os quatro textos existentes por idioma; Avaliação de maturidade / Maturity assessment reúne seis novos guias por idioma. Vinte documentos no total.
- Guias: preparação, quatro domínios, respostas/evidências, resultados, plano de ação e evolução. Identificação de documentação da aplicação, versão maturity-guides-v1, separada do snapshot do framework.
- Leitura PT-BR e inglês conferida na demonstração. Link interno Preparar a avaliação → Entender os quatro domínios e troca de idioma abriram o guia correspondente. Filtro por categoria retornou os seis guias de maturidade.
- Tela móvel 390×844 sem overflow da página (scrollWidth 375, innerWidth 390). Conteúdo tabular tem rolagem própria.
- Três testes da biblioteca aprovados: hashes/conteúdo, origem real, pares de tradução, categorias, links internos e restrição a arquivos enumerados. 26 testes frontend, build, Ruff e traduções aprovados.
- Instalação real e demonstração atualizadas, sem migration ou alteração nos registros de avaliação e ações.

Captura: outputs/SAPO-biblioteca-categorias.png. Validação funcional pelo agente, sem estudo com usuários externos.

## 9 de outubro — categorias expansíveis e guia à gestão

- Cinco categorias bilíngues: Comece aqui (4), Avaliação de maturidade (7), Políticas (0), Campanhas (0), Indicadores (0), por idioma.
- Clique no título abre/fecha documentos sem trocar o texto em leitura. Recolhimento e expansão conferidos; teclado Enter também recolhe. Botões expõem aria-expanded e aria-controls.
- Categoria do guia selecionado abre ao navegar por link ou trocar de idioma. Categorias vazias exibem mensagem ao abrir.
- Novo último guia: Apresentar o diagnóstico à gestão / Present the assessment to management. Leitura, tabela do roteiro e tradução conferidas na demonstração.
- Celular 390×844 sem overflow horizontal da página: scrollWidth 375, innerWidth 390.
- Três testes da biblioteca, 26 frontend, build, Ruff e traduções aprovados. Empresa e demonstração atualizadas, sem alteração de esquema ou dados de avaliações.

Captura: outputs/SAPO-biblioteca-expansivel.png. Validação funcional feita pelo agente.

## 9 de outubro — público das campanhas de conscientização

Ambiente descartável sapo-maturity-ui-5da4dd41, sem usar dados reais:
- Nova navegação entre maturidade e biblioteca, com subitens de maturidade ocultos na área de campanhas. Liberação após as 73 respostas salvas, também verificada no servidor.
- Modelo CSV UTF-8 PT-BR/EN com nome, e-mail, data de entrada e setor. Download servido por rota autenticada com Content-Disposition attachment; conteúdo/cabeçalhos testados na API. A primeira tentativa de observar download por data URI no navegador não completou; foi substituída pela rota dedicada.
- Planilha inválida mostrou erros de e-mail, duplicidade e data impossível, com confirmação desabilitada e nenhuma gravação.
- Prévia válida de duas pessoas e dois setores permaneceu ao consultar a biblioteca e voltar. Confirmação gravou ambas as pessoas, datas e setores. Recarregar preservou a lista.
- Interface em PT-BR e inglês conferida, incluindo formatos de datas, botão do modelo e tabela. Celular 390×844 sem overflow horizontal da página (scrollWidth 375, innerWidth 390); tabelas com rolagem própria.
- 28 testes frontend e build aprovados; quatro casos backend (importação nova e legada em SQLite/PostgreSQL), mais verificação do download nos dois bancos. Migration upgrade/downgrade/check em PostgreSQL descartável, Ruff e traduções aprovados.
- Backup antes da migration 0011. Instalação real e demonstração atualizadas; a nova coluna permite datas desconhecidas em pessoas históricas.

Captura: outputs/SAPO-campanhas-importacao.png. Revisão funcional pelo agente, sem pesquisa com usuários externos.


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
