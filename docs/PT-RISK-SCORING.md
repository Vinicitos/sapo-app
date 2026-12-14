# Pontuação e faixas de risco de pessoas e setores

**Guia local SAPO — risk-guides-v1.** Este documento explica o cálculo existente do índice operacional e a classificação local acrescentada à aplicação. As faixas são critérios locais de priorização, não classificações oficiais do framework, probabilidades de incidente ou critérios automáticos de punição.

## O que o índice representa

O índice reúne três resultados observados: interação com phishing por clique, reporte e conclusão de treinamento. Varia de **0 a 100; menor é melhor** dentro desta regra. É separado da nota de maturidade, da gravidade de incidentes e de uma avaliação completa de risco da organização.

Concluir treinamento não demonstra, por si só, competência. O índice não inclui impactos, ativos, todos os controles técnicos ou a dificuldade de cada campanha. QR Code, respostas, anexos, macros, dados informados e falhas de entrega têm registros próprios, mas não acrescentam pesos a este cálculo.

## 1. Selecionar as observações

- Use o período selecionado em Campanhas de conscientização.
- Somente campanhas **Em andamento** e **Concluídas** participam do cálculo; Planejadas, Bloqueadas e Arquivadas ficam fora.
- Para cliques e reportes, considere resultados conhecidos entre entregas confirmadas. Registros antigos com envio confirmado mantêm a interpretação de entrega.
- Para treinamento, considere apenas conclusões conhecidas: Concluiu ou Não concluiu. Sem medição não significa Não concluiu.
- Cada participação é uma observação. Na mesma dimensão, some os positivos e divida pelo total de resultados conhecidos; não faça média simples dos percentuais de campanhas.

Consulte [indicadores e denominadores](PT-CAMPAIGN-INDICATORS.md) para os detalhes de coleta.

## 2. Calcular a pontuação individual

`C = cliques confirmados ÷ resultados conhecidos de clique com entrega × 100`

`R = reportes confirmados ÷ resultados conhecidos de reporte com entrega × 100`

`T = conclusões confirmadas ÷ resultados conhecidos de treinamento × 100`

`Índice individual = (C + (100 − R) + (100 − T)) ÷ 3`

As três dimensões têm o mesmo peso. Se qualquer denominador for zero, aquela taxa é desconhecida: a pessoa fica **Sem medição**, sem pontuação e sem faixa de risco. Não substitua uma observação ausente por zero.

| Exemplo fictício | Cliques C | Reportes R | Conclusão T | Cálculo | Índice | Faixa |
|---|---|---|---|---|---|---|
| Pessoa A | 10% | 70% | 80% | (10 + 30 + 20) ÷ 3 | 20 | Baixo |
| Pessoa B | 40% | 50% | 70% | (40 + 50 + 30) ÷ 3 | 40 | Médio |
| Pessoa C | 70% | 10% | 40% | (70 + 90 + 60) ÷ 3 | 73,33… | Alto |
| Pessoa D | 10% | Sem medição | 80% | Uma dimensão desconhecida | Sem medição | Sem medição |

## 3. Aplicar as faixas locais

| Faixa | Condição exata | Interpretação sugerida |
|---|---|---|
| Baixo | 0 ≤ índice < 30 | Acompanhar e manter reforço educativo |
| Médio | 30 ≤ índice < 60 | Investigar lacunas e priorizar ações de apoio |
| Alto | 60 ≤ índice ≤ 100 | Priorizar análise de contexto e intervenção educativa |
| Sem medição | Alguma das três dimensões desconhecida | Completar a coleta antes de classificar |

**30 é Médio; 60 é Alto.** A classificação usa o valor calculado antes do arredondamento de apresentação. As faixas têm a versão `sapo-operational-risk-bands-v1`; a fórmula permanece `sapo-operational-risk-v1`. São critérios implementados localmente, revisáveis em uma nova versão.

O [guia anterior de interpretação](PT-RISK-INTERPRETATION.md) continua válido quanto à fórmula e às limitações. Esta edição acrescenta as faixas locais e a visão por setor. Não cria faixas oficiais do framework.

## 4. Calcular o risco de setores e da empresa

O setor recebe a **média simples das pontuações individuais disponíveis** das pessoas atualmente cadastradas naquele setor. Quem não tem as três dimensões medidas não entra na média e não é classificado como baixo risco. Um setor sem pessoas pontuadas aparece Sem medição. A faixa do setor usa os mesmos limites da pontuação individual.

Exemplo: um setor com pessoas A = 20, B = 40 e D = Sem medição recebe `(20 + 40) ÷ 2 = 30`, portanto **Médio**. A ausência da pessoa D não reduz a pontuação. A quantidade de campanhas de uma pessoa não aumenta seu peso na média do setor.

A empresa recebe a média de todas as pessoas com pontuação, não uma média das médias dos setores. Um setor com uma pessoa e outro com dez não têm o mesmo peso por serem dois setores.

A visão de risco agrupa pelo **setor atual do cadastro**. Rankings históricos de campanhas continuam usando o setor registrado na participação; são perspectivas diferentes. O filtro de ano seleciona campanhas pela data da campanha, sem produzir uma reconstrução do cadastro de pessoas naquele ano.

## 5. Ler a tela e decidir ações

- Os cartões mostram quantas pessoas e quantos setores estão em cada faixa. Sem medição é indicado separadamente.
- As tabelas mostram pontuação e classificação; não há coluna Cobertura. O total de pessoas com pontuação continua visível para contextualizar a média da empresa.
- Clique em Nome ou Setor para ordenar alfabeticamente; clique em Pontuação ou Risco para ordenar numericamente. Um novo clique inverte a ordem. Valores sem pontuação ficam ao final nas duas direções.
- Compare períodos, públicos e dificuldades semelhantes. Confirme a qualidade dos dados antes de atribuir uma mudança à aprendizagem.
- Use os resultados para orientação, desenho de campanhas, apoio e reavaliação. Não trate o índice como característica permanente da pessoa nem como decisão disciplinar automática.

Para ampliar a análise, consulte o [catálogo de indicadores](PT-INDICATOR-CATALOG.md) e a [revisão do programa](PT-PROGRAM-REVIEW.md).
