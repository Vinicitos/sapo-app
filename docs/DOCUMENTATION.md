# Documentação do programa SAPO

Consulte o [índice completo da biblioteca independente](../biblioteca/README.md). Para atualizar essa pasta a partir da edição empacotada: `python operations/Sync-Library.py`. O comando também verifica links locais e integridade das fontes.

## Edição atual

A biblioteca `library-v10` contém 50 documentos, 25 por idioma. A edição acrescenta a pontuação e as faixas de risco PT/EN (`risk-guides-v1`) e preserva os 48 documentos anteriores, incluindo o catálogo de 48 indicadores (`indicator-catalog-v1`), os questionários, os guias de pontuação e as demais orientações do programa.

Os oito documentos do snapshot oficial permanecem intactos. Os novos guias são documentação de apoio da aplicação e propostas adaptáveis; não publicam regras oficiais, não criam funcionalidades nem modificam perguntas, pesos, resultados ou dados da empresa. As versões anteriores continuam identificadas no índice.

## Pontuação e faixas de risco

[Português](PT-RISK-SCORING.md) · [English](EN-RISK-SCORING.md). Disponível em Indicadores na aplicação e na pasta `biblioteca/`. Explica taxas, denominadores, exemplos, faixas locais, média por setor, ordenação e limites. A edição preserva os 48 documentos anteriores e acrescenta dois guias `risk-guides-v1`.

## Guias desta entrega

| Categoria | Português | English |
|---|---|---|
| Campanhas | [Planejar o programa anual](PT-PROGRAM-PLANNING.md) | [Plan the annual program](EN-PROGRAM-PLANNING.md) |
| Campanhas | [Phishing educativo](PT-PHISHING-CAMPAIGNS.md) | [Educational phishing](EN-PHISHING-CAMPAIGNS.md) |
| Campanhas | [Treinamentos](PT-TRAINING-CAMPAIGNS.md) | [Awareness training](EN-TRAINING-CAMPAIGNS.md) |
| Indicadores | [Indicadores e cobertura](PT-CAMPAIGN-INDICATORS.md) | [Indicators and coverage](EN-CAMPAIGN-INDICATORS.md) |
| Indicadores | [Índice operacional de risco](PT-RISK-INTERPRETATION.md) | [Operational risk index](EN-RISK-INTERPRETATION.md) |
| Indicadores | [Revisão e próximo ciclo](PT-PROGRAM-REVIEW.md) | [Review and next cycle](EN-PROGRAM-REVIEW.md) |
| Indicadores | [Catálogo de 48 indicadores](PT-INDICATOR-CATALOG.md) | [Catalog of 48 indicators](EN-INDICATOR-CATALOG.md) |

Na aplicação, esses textos aparecem em **Campanhas** e **Indicadores**. Todos têm identificador estável PT/EN, versão, origem, SHA-256 e links internos. O manifesto fica em `backend/app/modules/framework_library/content/manifest.json`, e os Markdown exibidos são empacotados na pasta `documents` ao lado dele. As cópias desta pasta `docs` têm links ajustados para leitura no projeto.

O catálogo informa por que coletar, fórmula, unidade, direção, fonte, frequência e disponibilidade. Inclui tempo até o primeiro reporte, concentração acima de 50% por área, recorrência e conhecimento. Fórmulas atuais foram conferidas em `campaign_services.py`, `records.py` e nos guias de maturidade; medidas adicionais são propostas sem alteração do banco ou de painéis. Horários por participante, prazos individuais e testes pré/pós exigem coleta nova.

## Questionário fora da aplicação

[Questionário de maturidade em português](PT-MATURITY-QUESTIONS.md) e [Maturity questionnaire in English](EN-MATURITY-QUESTIONS.md): 73 itens em tabelas por domínio, com código, tipo, pergunta principal vinculada, enunciado, descrição e opções de resposta. Disponíveis na categoria Avaliação de maturidade da aplicação e na pasta `biblioteca/`, para consulta independente.

## Medição, pontuação e interpretação

[Como medir e interpretar resultados](PT-SCORING-AND-INTERPRETATION.md) · [How to measure and interpret results](EN-SCORING-AND-INTERPRETATION.md). Guia de consulta com escalas, máximos, faixas locais propostas, agregação, exemplos, leitura de gráficos, evolução e distinção entre maturidade, indicadores e risco. Disponível na categoria Avaliação de maturidade da aplicação e na pasta `biblioteca/`. A categoria Indicadores reúne os guias complementares de campanhas, cobertura e risco.

## Percurso de leitura

1. Comece aqui: propósito, início e ciclo de vida.
2. Avaliação de maturidade: preparação, evidências, resultado, ações, evolução e apresentação à gestão.
3. Políticas: conteúdo da Política de Conscientização e Anexo A de orientação e recorrência.
4. Campanhas: planejamento anual, fluxo, guia geral, phishing e treinamentos.
5. Indicadores: denominadores e cobertura, interpretação do índice e decisões para o próximo ciclo.

## Próximas pautas propostas

- Modelos de briefing e de comunicação de campanha, sem conteúdo malicioso ou disparos automáticos.
- Catálogo de temas por público e roteiro de integração de novos colaboradores.
- Instrumentos de conhecimento e linha-base comportamental, sujeitos à revisão metodológica antes de se tornarem critérios do Assessment.
- Procedimentos revisados por controle e metodologia oficial de maturidade, incluindo pesos, faixas e N/A, dependentes de aprovação e publicação próprias.

Essas pautas não são funcionalidades entregues nem obrigações já aprovadas. A manutenção deve preservar snapshots e distinguir sugestão editorial, regra local da aplicação e conteúdo oficial.

## Fontes e verificação editorial

O README e o guia de contribuição do repositório `Vinicitos/sapo_security_awareness` foram consultados via conexão GitHub em 26/11/2026. A cópia da aplicação permanece separada do repositório principal; esta entrega não altera silenciosamente o snapshot nem representa publicação no GitHub.

As definições de indicadores foram conferidas contra `campaign_services.py` e `CAMPAIGN-DASHBOARDS.md`. Referências complementares: [NIST SP 800-50 Rev. 1](https://csrc.nist.gov/pubs/sp/800/50/r1/final), para aprendizagem e melhoria contínua, e [NIST Phish Scale](https://csrc.nist.gov/pubs/tn/2276/final), para dificuldade de detecção de phishing. Os roteiros são propostas locais, não uma transcrição de requisitos dessas publicações.
