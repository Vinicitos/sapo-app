# Como medir, pontuar e interpretar os resultados do SAPO

Guia de consulta da aplicação SAPO (Security Awareness Program Open-source), dentro ou fora do sistema. Descreve o cálculo implementado e suas limitações. Exemplos numéricos são fictícios.

[English version](EN-SCORING-AND-INTERPRETATION.md) · [Questionário completo](PT-MATURITY-QUESTIONS.md)

## 1. O que cada número significa

| Medida | O que representa | Como interpretar |
|---|---|---|
| Preenchimento do questionário | Perguntas respondidas em relação às 73 perguntas | 73/73 indica preenchimento completo, não maturidade máxima. |
| Conclusão declarada | Respostas “Sim” ou “Completo” | Descreve práticas declaradas; não é a nota ponderada nem comprovação de eficácia. |
| Maturidade por domínio | Pontos das respostas, normalizados de 0 a 5 | Quanto maior, maior a pontuação das práticas declaradas segundo os critérios aprovados. |
| Maturidade geral, quando escolhida | Agregação dos quatro domínios | A interpretação depende da forma de agregação escolhida. Não possui faixa geral de classificação. |
| Taxas de campanha | Eventos ou conclusões entre observações conhecidas | Sempre ler com período, público e cobertura. |
| Índice operacional de risco | Combinação de cliques, reportes e conclusão de treinamento, de 0 a 100 | Menor é melhor dentro da regra local; não é probabilidade de incidente. |

A maturidade descreve a estrutura e as práticas do **programa de conscientização**. Não mede sozinha todo o risco da empresa, o conhecimento individual ou o comportamento real de todos os colaboradores. Aumentar a participação em treinamentos não altera automaticamente a nota de maturidade.

## 2. Preparar uma avaliação confiável

Defina o escopo, a data da avaliação e quem responderá e revisará. Leia cada pergunta com sua descrição. Combine critérios de evidência entre os avaliadores: documentos aprovados, registros de execução, responsáveis, relatórios ou outras referências verificáveis.

A descrição das perguntas oferece contexto, mas não é uma rubrica completa de escolha entre níveis. A aplicação não determina automaticamente qual resposta uma evidência merece. Por exemplo, uma minuta de política não prova que a política foi aprovada, comunicada ou aplicada. Registre o que existe e as limitações da evidência; evite escolher a melhor resposta apenas por intenção ou planejamento.

As 73 entradas incluem 15 perguntas principais e 58 subperguntas. Cada uma recebe sua própria resposta. As quatro observações livres e os textos de evidência não acrescentam pontos. Não há pontos extras por quantidade de documentos anexados ou tamanho da justificativa.

## 3. Converter respostas em pontos

A proposta local atual usa estas escalas:

| Tipo de pergunta | Resposta | Pontos |
|---|---|---:|
| Principal | Não | 0 |
| Principal | Parcial | 1 |
| Principal | Mediano | 2 |
| Principal | Majoritariamente | 3 |
| Principal | Completo | 4 |
| Subpergunta | Não | 0 |
| Subpergunta | Sim | 1 |

Perguntas principais e subperguntas **contribuem simultaneamente**. Uma principal vale no máximo 4 pontos e uma binária, 1. Não se calcula uma média por família de perguntas nem se substituem as subperguntas pela resposta da principal. Os números também não significam que “Parcial” seja uma medição comprovada de 25% de implantação.

**Resposta ausente:** não é convertida em zero e impede a conclusão da pontuação. **Não aplicável:** não existe regra implementada para retirar a pergunta do denominador. Se algum item não se aplica, esclareça a metodologia antes de concluir; não responda “Não” ou “Completo” apenas para liberar o resultado.

## 4. Calcular a nota de cada domínio

`Nota do domínio = soma dos pontos obtidos ÷ máximo do domínio × 5`

| Domínio | Principais × 4 | Subperguntas × 1 | Máximo |
|---|---:|---:|---:|
| Governança | 4 × 4 = 16 | 16 × 1 = 16 | 32 |
| Pessoas e Cultura | 3 × 4 = 12 | 11 × 1 = 11 | 23 |
| Gestão Técnica | 4 × 4 = 16 | 19 × 1 = 19 | 35 |
| Métricas e Indicadores | 4 × 4 = 16 | 12 × 1 = 12 | 28 |
| Total | 60 | 58 | 118 |

**Exemplo:** com todos os 20 itens de Governança respondidos, a organização soma 16 pontos. A nota é `16 ÷ 32 × 5 = 2,50`. Isso corresponde à metade dos pontos possíveis nesse domínio; não significa que a empresa esteja “50% segura”.

A normalização permite mostrar todos os domínios na escala 0–5. Os pontos brutos e máximos continuam diferentes. Calcule com os valores originais e arredonde apenas a apresentação; o sistema preserva precisão e normalmente exibe até duas casas decimais.

## 5. Interpretar as faixas

As faixas abaixo são a **proposta local atual**, sujeita à revisão e aprovação da empresa. São intervalos inclusivos de **pontos brutos**, anteriores à normalização. O resultado encerrado usa a política aprovada e preservada naquela avaliação.

| Domínio | Incompleto | Parcial | Mediano | Majoritariamente | Completo |
|---|---:|---:|---:|---:|---:|
| Governança | 0–8 | 9–17 | 18–25 | 26–31 | 32 |
| Pessoas e Cultura | 0–7 | 8–14 | 15–20 | 21–22 | 23 |
| Gestão Técnica | 0–10 | 11–20 | 21–30 | 31–34 | 35 |
| Métricas e Indicadores | 0–7 | 8–14 | 15–20 | 21–27 | 28 |

No exemplo anterior, 16 pontos de Governança ficam em **Parcial**, embora a nota apresentada seja 2,50/5. Não use faixas universais como “de 2 a 3 é Mediano”: os limites pertencem a cada domínio. “Completo” indica a pontuação máxima conforme as respostas e regras, sem certificar a eficácia ou a conformidade do programa.

A proposta ajusta divergências da referência original, inclusive o domínio Métricas, cujas perguntas permitem 28 pontos enquanto uma tabela indicava 26. Consulte a [revisão metodológica](METHODOLOGY-REVIEW.md). Aprovação local não equivale a publicação oficial do framework.

## 6. Escolher e calcular a nota geral

| Opção na aplicação | Regra | Consequência |
|---|---|---|
| Somente por domínio | Não calcula uma nota geral | Mantém as quatro notas separadas. |
| Mesmo peso por domínio | Soma das quatro notas exatas ÷ 4 | Cada domínio tem a mesma participação no resultado geral. |
| Proporção dos pontos | Soma de todos os pontos obtidos ÷ soma dos máximos × 5 | Domínios com maior máximo contribuem mais para a nota geral. |

**Exemplo com todos os itens respondidos:**

| Domínio | Pontos | Nota apresentada |
|---|---:|---:|
| Governança | 16/32 | 2,50 |
| Pessoas e Cultura | 12/23 | 2,61 |
| Gestão Técnica | 21/35 | 3,00 |
| Métricas e Indicadores | 14/28 | 2,50 |

- Mesmo peso por domínio: `(16/32 × 5 + 12/23 × 5 + 21/35 × 5 + 14/28 × 5) ÷ 4 ≈ 2,65`.
- Proporção dos pontos: `(16 + 12 + 21 + 14) ÷ 118 × 5 ≈ 2,67`.

Ambos estão corretos para suas respectivas regras. Não troque a agregação entre ciclos e conclua que a diferença representa melhoria. Não há classificação geral “Incompleto/Completo” implementada; as faixas são por domínio. Uma média também pode esconder uma lacuna importante de Governança ou outro domínio.

## 7. Fazer o percurso na aplicação

1. Responda as perguntas e salve o progresso. Confira evidências e eventuais divergências entre enunciado e descrição, como a questão 4.4 sinalizada no [questionário](PT-MATURITY-QUESTIONS.md).
2. Clique em **Revisar e enviar avaliação**. A confirmação explica que as respostas iniciais serão bloqueadas; cancelar permite continuar a edição.
3. Em **Resultados**, revise os critérios, confirme a aplicabilidade e escolha explicitamente a agregação. A empresa aprova sua política local.
4. Conclua e preserve o resultado. O sistema mantém respostas, critérios, responsável e data usados no cálculo.
5. Consulte os quatro domínios no gráfico de teia e nos cartões. Use a visão por domínio para orientar prioridades, considerando evidências e contexto, não somente a menor nota.
6. No **Plano de ação**, revise as sugestões das respostas diferentes de Sim/Completo e defina responsáveis, prazos e evidências de realização. Prioridade administrativa não equivale a risco calculado.

## 8. Acompanhar a evolução sem perder a referência

**Inicial** mostra o resultado preservado da avaliação. **Atual** usa as reavaliações registradas, aplicando os mesmos critérios. A data apresentada identifica a observação correspondente. Consultar Atual não reescreve as respostas iniciais.

Concluir uma tarefa não muda a nota automaticamente. Depois de implementar a melhoria, reavalie a questão com nova resposta e evidência. Na tela **Evolução**, várias questões podem ser registradas juntas: o conjunto gera um único ciclo R1, R2… e um ponto por domínio nos gráficos de linha. Registros individuais antigos continuam separados.

Uma nota pode melhorar, permanecer igual ou cair. Uma queda pode representar regressão real ou uma avaliação mais rigorosa; investigue antes de atribuir uma causa. No gráfico de teia, pontos mais distantes do centro indicam notas maiores; o formato ou a área do polígono não é uma nova nota. Nas linhas, cada ponto representa um ciclo registrado, sem provar relação causal entre uma tarefa e o resultado.

Antes de comparar, confira versão do questionário, critérios, agregação, escopo, qualidade das evidências e condições de avaliação. A normalização 0–5 não torna instrumentos diferentes automaticamente comparáveis.

## 9. Medir campanhas com denominadores e cobertura

As taxas usam somente campanhas Em andamento ou Concluída. Planejadas, Bloqueadas e Arquivadas não entram nas medições. Já a distribuição de tipos no painel considera campanhas não arquivadas, inclusive planejadas e bloqueadas.

| Indicador | Cálculo |
|---|---|
| Cliques | Cliques confirmados ÷ resultados de clique conhecidos entre participações com envio confirmado × 100 |
| Reportes | Reportes confirmados ÷ resultados de reporte conhecidos entre participações com envio confirmado × 100 |
| Aberturas | Aberturas confirmadas ÷ resultados de abertura conhecidos entre participações com envio confirmado × 100 |
| Conclusão de treinamento | Conclusões confirmadas ÷ resultados de conclusão conhecidos × 100 |
| Cobertura de uma medição | Observações conhecidas ÷ observações elegíveis para aquela medição × 100 |

Dez participações têm envio confirmado; oito resultados de clique são conhecidos e seis são positivos. **Cliques: 6/8 = 75%. Cobertura: 8/10 = 80%.** As duas observações desconhecidas não viram “Não”. Sem denominador conhecido, o resultado é Sem medição, não 0%.

Uma pessoa em três campanhas pode contribuir com três participações. Não confunda participações com pessoas únicas. Para consolidar, some numeradores e denominadores: 2/4 e 1/6 produzem 3/10 = 30%, não a média simples dos percentuais. Conclusão de treinamento mede participação registrada, não necessariamente aprendizagem.

O desempenho usado no ranking de phishing é a média de `(100 − taxa de cliques)` e `taxa de reportes`, exigindo ambas; o ranking de treinamento usa conclusão. Nos rankings, maior é melhor. Amostra, exposição e dificuldade da campanha limitam comparações entre pessoas e setores. Detalhes no [guia de indicadores](PT-CAMPAIGN-INDICATORS.md).

## 10. Interpretar o índice operacional de risco

Para cada pessoa com as três dimensões medidas no período:

`Índice = (taxa de cliques + (100 − taxa de reportes) + (100 − taxa de conclusão de treinamento)) ÷ 3`

Com 20% de cliques, 40% de reportes e 80% de conclusão: `(20 + 60 + 20) ÷ 3 ≈ 33,3/100`. **Menor é melhor** dentro dessa regra. Se uma dimensão é desconhecida, não há pontuação individual; não complete a falta com zero.

O índice da empresa é a média das pessoas com pontuação, não de todas as participações. Informe quantas pessoas foram medidas: duas com pontuação entre dez cadastradas representam cobertura de 20%. Um índice calculado para duas pessoas não descreve as outras oito.

Este índice local não tem faixas oficiais baixo/médio/alto, não mede probabilidade de incidente e não altera a maturidade. Não o use como decisão automática de sanção. Veja [interpretação de risco](PT-RISK-INTERPRETATION.md).

## 11. Apresentar resultados e decidir ações

Uma apresentação útil informa resultado, regra, período, público, cobertura, evidências e limitações. Mostre os domínios separadamente, descreva as lacunas prioritárias e associe cada decisão a responsável, prazo e forma de verificar a melhoria.

| Registrar | Exemplo de informação necessária |
|---|---|
| Instrumento e critérios | Questionário utilizado e política aprovada |
| Período e escopo | Data/ciclo da avaliação, campanhas e público incluídos |
| Base do cálculo | Pontos/máximos ou positivos/conhecidos; quantidade sem medição |
| Resultado e referência | Inicial e Atual, com datas e agregação comparável |
| Evidência e limite | O que sustenta a resposta e o que ainda não foi verificado |
| Decisão | Ação, responsável, prazo e critério de reavaliação |

Defina metas locais a partir da linha-base e das necessidades da organização. Os números ilustrativos deste guia não são metas universais nem limites aprovados.

## Fontes do próprio projeto

- [Escalas e faixas propostas](../backend/app/modules/maturity/policy.py), [cálculo e preservação do resultado](../backend/app/modules/maturity/results.py) e [reavaliações](../backend/app/modules/maturity/evolution.py).
- [Indicadores, rankings e índice operacional](../backend/app/modules/awareness/campaign_services.py).
- [Metodologia](ASSESSMENT.md), [revisão metodológica](METHODOLOGY-REVIEW.md) e [pilares do Assessment](ASSESSMENT-PILLARS.md).
- [Revisão do programa e próximo ciclo](PT-PROGRAM-REVIEW.md).
