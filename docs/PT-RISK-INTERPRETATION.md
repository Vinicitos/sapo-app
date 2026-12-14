# Interpretar o índice operacional de risco

**Guia de apoio SAPO — versão program-guides-v1.** O índice descrito aqui é a regra local da aplicação, identificada como sapo-operational-risk-v1. Não é um método oficial do framework, uma reprodução de algoritmo de fornecedor ou uma probabilidade de comprometimento.

## Objetivo e responsáveis

Identificar onde investigar lacunas de orientação e qualidade de dados. O responsável pelo programa confere o período e as medições; Segurança examina contexto e dificuldade; gestores apoiam melhorias. Resultados individuais devem ficar restritos a quem precisa orientar e acompanhar.

O índice não mede sozinho o risco total da empresa: não inclui todos os ativos, impactos, controles técnicos, ameaças ou condições de trabalho. Conclusão de treinamento representa participação medida, não uma demonstração automática de competência.

## Como a aplicação calcula

Para cada pessoa no período selecionado:

`índice = (taxa de cliques + (100 − taxa de reportes) + (100 − taxa de conclusão de treinamento)) / 3`

As taxas seguem os denominadores de resultados conhecidos descritos no [guia de indicadores](PT-CAMPAIGN-INDICATORS.md). Somente campanhas Em andamento e Concluída entram nas medições. A pessoa precisa das três dimensões medidas para receber pontuação. Com uma ou duas, aparece Sem medição e a cobertura indica quantas dimensões existem.

O valor varia entre 0 e 100; menor é melhor dentro desta regra. A empresa recebe a média simples das pessoas elegíveis, e não a média de todas as participações. A cobertura geral é a quantidade de pessoas com pontuação em relação ao público cadastrado disponível. O filtro de período afeta as observações, não transforma pessoas sem observações naquele período em baixo risco.

## Exemplos fictícios

- Cliques 20%, reportes 40% e conclusão 80% resultam em (20 + 60 + 20)/3 ≈ 33,3.
- Se o reporte for desconhecido, a mesma pessoa não recebe pontuação. Não substitua o desconhecido por zero.
- Se duas pessoas têm índices 33,3 e 80, a média é aproximadamente 56,7. Com dez pessoas cadastradas, apenas 2/10 têm pontuação: a cobertura é 20%, e o número não descreve adequadamente as oito restantes.

Os números são exemplos de cálculo, não limites de classificação. Não há faixas oficiais baixo, médio ou alto neste índice.

## Roteiro de interpretação

1. Confira período, número de pessoas com pontuação e cobertura de cada taxa.
2. Verifique mudanças no público, volume de participações, fontes e dificuldade das campanhas.
3. Examine as três dimensões separadamente antes de escolher ações. A mesma média pode esconder dificuldades diferentes.
4. Converse reservadamente sobre barreiras e ofereça apoio ou ajustes do programa.
5. Registre ação, responsável, prazo e como avaliar o resultado em condições comparáveis.

Se a pontuação cair porque pessoas sem medição saíram do conjunto elegível, não declare melhora de todo o programa. Mudanças de composição e cobertura devem acompanhar qualquer comparação. Uma pessoa pode clicar e depois reportar; preserve os dois eventos.

## Limites e registro da decisão

Não use índice ou ranking como decisão automática de sanção, contratação ou concessão de acesso. O [Anexo A](PT-AWARENESS-ACCOUNTABILITY.md) separa aprendizagem e análise de descumprimento. Incidentes reais exigem avaliação e resposta próprias.

Documente versão da regra, período, cobertura, contexto, limitações e ações. O índice não altera a maturidade. Mudanças metodológicas futuras devem ter versão explícita e revisão de comparabilidade, sem reescrever resultados anteriores como se a regra fosse a mesma.

Continue com [revisão do programa](PT-PROGRAM-REVIEW.md).
