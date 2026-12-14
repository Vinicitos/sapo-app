# Painéis de campanhas / Campaign dashboards

## Percurso / Workflow

Após responder e salvar as 73 perguntas de maturidade, abra **Campanhas de conscientização**. Importe o CSV com nome, e-mail, data de entrada e setor; a prévia não grava dados. Ao confirmar, a aplicação abre a Visão geral e revela cinco subpáginas na barra lateral. Na biblioteca, os subitens ficam ocultos. **Gerenciar participantes** permite novas importações.

After saving all 73 maturity answers, open **Awareness campaigns** and import the four-column employee CSV. Preview is read-only. Confirmation opens Overview and reveals five contextual sidebar pages. Manage participants allows further imports.

## Visão geral / Overview

A lista apresenta campanhas de phishing e treinamento, inclusive arquivadas. Os quatro cartões mostram Total de campanhas não arquivadas, Média de cliques no phishing, Média de e-mails reportados e Média de treinamentos concluídos. Os percentuais consolidados usam positivos/resultados conhecidos no período, ponderados pelas observações; não são médias simples entre campanhas. Somente Em andamento e Concluída entram nas taxas. Ausência de medição permanece Sem medição.

The list includes archived records. The four tiles show total non-archived campaigns, average phishing click rate, average reporting rate and average training completion rate for the selected period. Rates use positive/known observations across In progress and Completed campaigns, not an unweighted mean of campaign percentages. Unknown results remain Not measured.

## Registros e medições / Records and measurements

**Registrar campanha** cadastra título, tema, datas, responsável, status, evidência e participantes. **Editar** atualiza o registro com revisão otimista: uma edição desatualizada recebe conflito, sem sobrescrever a outra. Os eventos são manuais nesta entrega; cadastrar uma campanha não envia e-mails nem oferece cursos. GoPhish e LMS continuam para fases posteriores.

Somente campanhas Em andamento ou Concluída entram nos gráficos, rankings e risco. Cada participação é uma observação; a mesma pessoa em três campanhas contribui com três observações. Planejada, Bloqueada e Arquivada ficam fora da medição.

Cada evento aceita Sim, Não ou Sem medição. Treinamentos usam os rótulos Concluiu e Não concluiu, mantendo Sem medição para resultados ainda não registrados. Abertura, clique e reporte positivos exigem envio confirmado. Clique não implica abertura: uma imagem de rastreamento pode estar bloqueada. Treinamento registra somente conclusão. Participantes inscritos mas sem resultado não são contabilizados como reprovados. Dados antigos sem abertura continuam sem medição.

Create and edit campaign records with explicit nullable events. Only In progress and Completed records feed measurements. A participation is an observation. Positive phishing events require recorded delivery; clicks do not imply opens. Training records completion only. No emails are sent or courses delivered by this version.

## Indicadores e gráficos / Indicators and charts

- Barras de phishing: envios confirmados, aberturas, cliques e reportes confirmados. A cobertura por evento aparece abaixo das barras; zero medido difere de ausência de medição.
- Linhas de phishing: taxa de cliques e taxa de reportes por campanha. Denominador: resultados conhecidos daquele evento entre pessoas com envio confirmado.
- Barras de treinamento: Concluiu e Não concluiu, somente entre resultados conhecidos. Uma pessoa em duas campanhas representa duas participações; resultados ausentes permanecem sem medição.
- Linha de treinamento: taxa de conclusão entre resultados conhecidos, por campanha.
- Taxas consolidadas: soma de eventos positivos / soma de resultados conhecidos × 100; não é média simples dos percentuais das campanhas.
- Pontos em ordem de data e id. Distância horizontal é sequência de campanhas, não tempo contínuo. Lacunas interrompem a linha; um ponto isolado não indica tendência. Tabelas acessíveis trazem taxas, datas e cobertura.

Phishing bars show deliveries, opens, clicks and reports. Training bars show completed and not completed observations; missing results are not failures. Lines show measured rates per campaign. Consolidated rates use observation-weighted totals, not mean campaign percentages. Missing data breaks lines, and chart spacing reflects sequence rather than elapsed time. Accessible data tables accompany charts.

## Rankings / Rankings

Usuários e setores têm até três destaques e três posições que precisam de atenção, com taxa e quantidade de participações. Sem medições suficientes, não entram no ranking.

Phishing: desempenho = ((100 − taxa de cliques) + taxa de reportes) / 2; exige as duas taxas. Treinamento: desempenho = taxa de conclusão. Quanto maior, melhor. Setores usam os snapshots registrados na campanha, preservando a classificação histórica mesmo se a pessoa mudar de setor. Empates são ordenados por nome/id; não há diferença de desempenho inferida nesses casos. Amostras pequenas são mostradas pela cobertura.

Top and attention rankings show rates and observations. Phishing performance averages inverted click rate and reporting rate; training uses completion rate. Department snapshots preserve historical attribution. Missing measurements are excluded; ties do not imply different performance.

## Risco: regra local versionada / Risk: versioned local rule

Versão: **sapo-operational-risk-v1**. Escala 0–100, menor é melhor.

Para cada pessoa no período:

`risco = (taxa de cliques + (100 − taxa de reportes) + (100 − taxa de conclusão)) / 3`

A pontuação só existe com as três taxas medidas. Eventos desconhecidos não são substituídos por Não. A pontuação da empresa é a média simples das pessoas elegíveis, com cobertura elegíveis / total de colaboradores. A tabela mostra todas as pessoas, inclusive sem pontuação. Não há faixas oficiais de classificação nem conexão com a pontuação de maturidade.

Este é um índice operacional local e transparente, criado para a aplicação; não reproduz o algoritmo proprietário do KnowBe4 nem é metodologia oficial do framework. A referência de produto explica um motor próprio com outros fatores: [SmartRisk Engine and Risk Score Guide](https://support.knowbe4.com/hc/en-us/articles/30048977242259-SmartRisk-Engine-and-Risk-Score-Guide).

Local score = average of click rate, inverted report rate and inverted training completion rate. All three measured dimensions are required. Organization risk is the equal-person mean among eligible users, with explicit coverage. This is not an official framework methodology or a reproduction of KnowBe4's proprietary algorithm. It does not modify maturity scores.

## Cronograma / Schedule

Selecione um ano ou informe outro entre 1900 e 9999. Cada atividade tem título, data, responsável, status e até 100 tarefas. Cada tarefa tem título, responsável, prazo, status e até 50 subtarefas com os mesmos campos, sem outro nível de recursão. Concluir a atividade exige data de conclusão; as tarefas e subtarefas mantêm seu próprio status. Não cria campanhas automaticamente nem sincroniza sistemas externos. Atividades antigas sem tarefas continuam acessíveis.

Choose a year, then create activities with an owner and date, tasks and subtasks. Limits: 100 tasks, 50 subtasks per task. Activity completion requires a completion date. Tasks have independent status and do not automatically create campaigns or sync external systems.

## Persistência e acesso / Persistence and access

Rotas dedicadas: `GET/POST /organizations/{id}/awareness/campaigns` e `PUT /organizations/{id}/awareness/campaigns/{record_id}`. GET aceita `year`. Todas exigem administrador da empresa local, respostas completas no perfil maturidade e colaboradores cadastrados. Participantes de outra organização são rejeitados. Escrita usa proteção de cabeçalho e revisão; consultas filtram empresa.

Dados usam `program_records.data` JSON já existente. `opened` é nullable e `tasks` usa lista validada; sem nova migration. Campos históricos de métricas/evidência são preservados ao editar. Rascunhos persistem entre páginas e biblioteca; saída é bloqueada enquanto houver alterações, com aviso antes de fechar/recarregar.

Dedicated campaign routes enforce organization access, maturity readiness and participant availability. Existing JSON persistence stores nullable opens and validated tasks; no schema migration. Drafts survive navigation and unsaved changes block logout.


## Página dedicada e preenchimento em lote

Listas abrem a página própria `#campanhas/phishing/{id}` ou `#campanhas/treinamento/{id}`; novos registros usam `/nova` até salvar. A página pode ser reaberta por URL, independentemente do ano filtrado no painel. Preenchimento em lote atua somente nos participantes inscritos, com Sim/Não/Sem medição, alcance completo ou apenas campos sem medição, atalhos por tipo e desfazer. Eventos inconsistentes rejeitam todo o lote; não inferem envio nem apagam dados de outros eventos. Ajustes individuais encerram o desfazer anterior. Os resultados só são gravados ao salvar; revisão otimista e dados históricos continuam preservados.


## Resultados detalhados por campanha / Detailed campaign results

A página de cada campanha apresenta um resumo acima da caixa Informações da campanha e uma tabela com nome, e-mail, setor, data da campanha e eventos por pessoa. Os cartões e o filtro Resultado selecionam eventos positivos (ou Não concluiu); a busca considera nome, e-mail e setor. O CSV exporta as linhas filtradas. Resultados do rascunho são identificados e só persistem ao salvar. A data exibida é a data da campanha, não um horário individual de envio.

Phishing: destinatários, entregues, abertos, clicados, QR Code escaneado, respondidos, anexo aberto, macro habilitada, dados informados, reportados e falha de entrega. Cada evento é independente; clique não comprova abertura do pixel. Interações positivas exigem entrega confirmada; falha de entrega não pode coexistir com entrega confirmada. Macro exige anexo aberto; dados informados exigem clique, QR Code ou anexo aberto. Não há prévia de e-mail porque esta versão não armazena modelos nem envia mensagens.

Os percentuais de entrega e falha usam resultados conhecidos do próprio evento. Os demais eventos usam resultados conhecidos entre entregas confirmadas. Ausência de medição aparece como tal, sem virar 0% ou Não. Não são taxas sobre todos os destinatários quando há resultados desconhecidos. Os eventos novos não modificam a fórmula de risco ou os rankings vigentes.

Treinamentos: somente Concluiu e Não concluiu, com quantidade de participações sem medição indicada separadamente. Não concluiu = conclusão explicitamente falsa, não ausência de preenchimento.

Each campaign has summary tiles and a searchable participant table, event filtering and filtered CSV export. Phishing covers delivery, opening, clicks, QR scans, replies, attachments, macros, data entry, reporting and bounces. Training uses Completed and Not completed only; unknown results stay unmeasured. Draft results are labeled and require saving. The displayed date is the campaign date, not an individual delivery timestamp. Rates use known results for each event; interactions require confirmed delivery. Existing risk and ranking formulas are unchanged.

Os campos novos são opcionais no JSON existente de participações; não há alteração de esquema ou descarte de dados. Registros anteriores usam `sent` como entrega confirmada; a edição os converte para `delivered` preservando o valor. Campos novos ausentes permanecem sem medição. Snapshots de e-mail são gravados nas próximas edições; antes disso, a tela usa o e-mail atual do cadastro.


## Faixas e ordenação de risco / Risk bands and sorting

Faixas locais adicionadas sem alterar a fórmula: Baixo (0 ≤ R < 30), Médio (30 ≤ R < 60), Alto (60 ≤ R ≤ 100); Sem medição não recebe faixa. Pessoas e setores têm distribuição por faixa. Setores usam a média simples das pontuações conhecidas de seus integrantes atuais; não usam média de participações. A tabela troca Cobertura por Risco e permite ordenar por nome, setor, taxas, pontuação e classificação, com valores ausentes ao final. Detalhes e exemplos: [Português](PT-RISK-SCORING.md) · [English](EN-RISK-SCORING.md).

Local bands are Low (<30), Medium (30 to <60) and High (60–100). Missing scores are unclassified. Current departments average scored people equally. Tables support heading-based sorting. Supplementary chart data and campaign information now open in modal dialogs with blurred backgrounds; closing campaign information preserves the unsaved draft.


## Planilhas de campanhas / Campaign spreadsheets

Em Informações da campanha, baixe o modelo CSV de phishing ou treinamento com os dados do rascunho e as pessoas cadastradas. A importação valida a planilha e mostra prévia antes de substituir os campos e participantes do rascunho. Nada é gravado até Salvar. [Guia de preenchimento e limites PT/EN](CAMPAIGN-SPREADSHEETS.md).
