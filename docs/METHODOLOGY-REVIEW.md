# Revisão metodológica — source-review-v1

Status: proposta para revisão, sem publicação ou aprovação. Fonte: catálogo source-v1 e leitura das regras estáticas da aba Output do anexo. Nenhuma resposta preenchida da empresa original foi usada. Fórmulas de Excel não são executadas pelo SAPO.

## Regras observadas

Perguntas principais usam Não/Parcial/Mediano/Majoritariamente/Completo, correspondendo a 0/1/2/3/4 nas regras da fonte. Subperguntas são Sim/Não, com contribuição 1/0. Principais e subperguntas contribuem simultaneamente ao domínio; não são uma única média por grupo. Observações não pontuam.

| Domínio | Principais | Binárias | Máximo pelo catálogo | Máximo na tabela de faixas |
| --- | ---: | ---: | ---: | ---: |
| Governança | 4 | 16 | 32 | 32 |
| Pessoas e Cultura | 3 | 11 | 23 | 23 |
| Gestão Técnica | 4 | 19 | 35 | 35 |
| Métricas e Indicadores | 4 | 12 | 28 | 26 |

## Divergências que precisam de decisão

- Governança: Output!C4 usa quatro para seis subperguntas; C8 e C10 usam quatro para três cada. As diferenças se compensam no total de 32, mas não representam os máximos reais dos grupos.
- Governança: tabela B16 inclui 18 na faixa mediana; B12 usa comparação estrita maior que 18, deixando 18 na faixa parcial. As faixas impressas se sobrepõem em 25; a expressão só muda para majoritária acima de 25.
- Pessoas e Cultura: F18 declara máximo 23 e F17 indica majoritário até 24. A expressão prioriza completo em 23, então o intervalo impresso não é coerente com o máximo.
- Gestão Técnica: J17 inclui 35 na faixa majoritária, mas J18 e J12 tratam 35 como completo.
- Métricas: N18 declara completo em 26, enquanto as perguntas permitem 28 e O11 soma 28. A expressão N12 chama 26 de completo e 27/28 de majoritário. A normalização P12 alcança 5 em 28. Assim, aumentar respostas pode piorar a classificação.
- N12 consulta rótulos em I14:I18 em vez de M14:M18; hoje os textos são iguais, mas a referência mistura domínios.
- Não foi identificada uma regra aprovada de maturidade geral. Não adotar média simples ou pesos por domínio por suposição.

## Proposta de cálculo para revisão

Implementação pura em `app/modules/maturity/policy.py`, versão `source-review-v1`: somar as contribuições observadas e obter o denominador pela soma dos máximos reais das perguntas. Normalizar cada domínio para 0–5 apenas quando estiver completamente respondido. Resultado parcial tem numerador e cobertura, mas score ausente. Faixas candidatas disponíveis para revisão; sem score geral ou N/A nesse serviço. Arredondamento não altera os valores usados no cálculo.

Os testes conferem os máximos 32/23/35/28, extremos zero/cinco, respostas ausentes e escalas desconhecidas. Isso valida a aritmética da proposta, não a aprovação da metodologia. A função não é exposta como pontuação da aplicação.

### Faixas propostas para revisão

Intervalos inclusivos sobre o numerador bruto, sem sobreposição. Preservam os limites coerentes da fonte; retiram o máximo da faixa majoritária e corrigem o máximo real de Métricas. Em Governança, 18 segue a tabela impressa e 26 segue a comparação usada para início da faixa majoritária. São decisões propostas, ainda não aprovadas.

| Domínio | Incompleto | Parcialmente completo | Medianamente completo | Majoritariamente completo | Completo |
| --- | --- | --- | --- | --- | --- |
| Governança | 0–8 | 9–17 | 18–25 | 26–31 | 32 |
| Pessoas e Cultura | 0–7 | 8–14 | 15–20 | 21–22 | 23 |
| Gestão Técnica | 0–10 | 11–20 | 21–30 | 31–34 | 35 |
| Métricas e Indicadores | 0–7 | 8–14 | 15–20 | 21–27 | 28 |

`proposed_band` e o campo `proposed_band` do cálculo candidato permitem conferir essa proposta em testes. O campo `band` oficial permanece ausente (`None`) e a proposta não é exposta como resultado sem aprovação local explícita. Testes cobrem todos os limites, rejeitam valores fora do máximo e verificam que aumentar o numerador nunca reduz a faixa proposta.

## Decisões para publicação

Confirmar participação simultânea de principais/subperguntas; aprovar denominadores; definir faixas sem sobreposição, com limites inclusivos explícitos e progressão monotônica; decidir N/A e agregação geral. Registrar exemplos aprovados nos limites 18/25, 23, 35 e 26/27/28. A publicação deverá criar versão imutável da política e snapshot do resultado; não alterar source-v1 silenciosamente.

## Diagnóstico que já pode ser usado

`answer-review-v1` classifica respostas salvas como sem resposta, ponto para revisar ou conclusão declarada (Sim/Completo). Não atribui gravidade, maturidade ou comprovação de eficácia. Evidências textuais continuam vinculadas à pergunta. O diagnóstico identifica a revisão da avaliação e nunca usa alterações ainda não salvas no formulário.

## Uso local na v1

A interface apresenta a proposta e exige aprovação explícita do administrador para sua empresa, incluindo aplicabilidade de todas as perguntas e agregação. Essa aprovação cria política local imutável, não publicação oficial do framework. O agente não aprova os critérios da instalação real em nome da empresa. N/A permanece sem regra; não se deve tratar pergunta inaplicável como Não apenas para concluir.
