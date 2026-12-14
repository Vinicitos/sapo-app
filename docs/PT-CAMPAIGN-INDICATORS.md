# Ler indicadores de campanhas e sua cobertura

**Guia de apoio SAPO — versão program-guides-v1.** As definições abaixo descrevem o comportamento atual da aplicação. Não estabelecem metas universais, faixas oficiais ou uma metodologia completa de avaliação de conhecimento.

## Objetivo e preparação

Usar números para decidir melhorias sem transformar ausência de dados em sucesso ou falha. O responsável pelo programa escolhe o período; quem mantém as medições confere fontes e exceções; a gestão recebe resultados com contexto e limitações.

Antes de interpretar o painel, confirme público, período, tipo de campanha, status, origem dos dados e resultados desconhecidos. Eventos são manuais. Planejada, Bloqueada e Arquivada ficam fora das medições; Em andamento e Concluída entram. A distribuição de tipos inclui todas as campanhas não arquivadas do período, inclusive planejadas e bloqueadas: ela usa um conjunto diferente das taxas de eventos.

## Definições usadas pelo SAPO

| Indicador | Cálculo e unidade |
|---|---|
| Distribuição de phishing | Campanhas de phishing não arquivadas / campanhas não arquivadas × 100. |
| Distribuição de treinamento | Campanhas de treinamento não arquivadas / campanhas não arquivadas × 100. |
| Taxa de cliques | Cliques positivos / resultados de clique conhecidos entre participações com envio confirmado × 100. |
| Taxa de reportes | Reportes positivos / resultados de reporte conhecidos entre participações com envio confirmado × 100. |
| Taxa de abertura | Aberturas positivas / resultados de abertura conhecidos entre participações com envio confirmado × 100. |
| Conclusão de treinamento | Conclusões positivas / resultados de conclusão conhecidos × 100. |
| Barras de treinamento | Participações cadastradas e conclusões confirmadas nas campanhas medidas. |

Cada participação em campanha é uma observação. Uma pessoa em três campanhas pode contar três vezes; a quantidade de participações não é a quantidade de pessoas únicas. As barras de phishing mostram contagens de eventos confirmados, não percentuais. Não some aberturas, cliques e reportes como se fossem pessoas diferentes.

## Cobertura e exemplos

Sem medição é desconhecido, diferente de Não. Se não existe denominador conhecido, a taxa permanece Sem medição, não 0%.

**Exemplo fictício:** dez participações têm envio confirmado. O resultado de clique é conhecido em oito, com seis Sim e dois Não. A taxa de clique é 6/8 = 75%; a cobertura da medição de clique é 8/10 = 80%. As outras duas participações não foram tratadas como Não. Confira resultados conhecidos de cada evento: a cobertura de reporte pode ser diferente da de clique.

Para consolidar campanhas, o SAPO soma resultados positivos e conhecidos. Campanha A com 2/4 cliques e B com 1/6 produzem 3/10 = 30%, não a média simples de 50% e 16,7%. Registre os denominadores ao comparar períodos.

## Leitura dos gráficos e rankings

As linhas mostram taxas por campanha, ordenadas por data e identificador. O espaçamento representa a sequência, não tempo contínuo. Uma lacuna interrompe a linha; um único ponto não estabelece tendência.

Rankings de phishing combinam a taxa de não clique e a de reporte; treinamento usa conclusão. Setores refletem o vínculo preservado no registro da campanha. Eles não são classificações oficiais de competência: diferenças de exposição, amostra e cenário limitam comparações, e empates não demonstram diferença de desempenho.

## Ficha de acompanhamento sugerida

Registre indicador, objetivo, período, público, fonte, numerador, denominador, desconhecidos, responsável pela validação, contexto e decisão. Defina metas localmente a partir de linha-base; não reutilize um percentual ilustrativo como exigência do framework.

Leia [interpretação do risco](PT-RISK-INTERPRETATION.md), [revisão do programa](PT-PROGRAM-REVIEW.md) e [phishing educativo](PT-PHISHING-CAMPAIGNS.md).
