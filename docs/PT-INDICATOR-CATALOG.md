# Catálogo de indicadores do SAPO

**Guia de apoio — versão indicator-catalog-v1.** Reúne 48 indicadores de maturidade, ações, campanhas, aprendizagem, cobertura e risco. As regras novas são sugestões adaptáveis do programa; não são critérios oficiais publicados, metas universais nem funcionalidades automaticamente ativadas pela leitura deste documento.

[English version](EN-INDICATOR-CATALOG.md) · [Como pontuar e interpretar](PT-SCORING-AND-INTERPRETATION.md) · [Indicadores e cobertura](PT-CAMPAIGN-INDICATORS.md)

## Como usar o catálogo

Escolha os indicadores que respondem a uma decisão concreta. Antes de coletar, defina responsável, público, período, fonte, objetivo e regra de cálculo. Uma direção favorável descreve a leitura esperada em condições comparáveis; não autoriza otimizar o número à custa da qualidade.

| Disponibilidade | Significado |
|---|---|
| Atual | O SAPO já calcula ou apresenta a medida na API ou na interface; alguns dados aparecem apenas no detalhe da campanha. |
| Derivável | Os registros existentes permitem apuração adicional, após conferir qualidade e escopo. O catálogo não adiciona esse cálculo aos painéis. |
| Nova coleta | Exige informações ainda não estruturadas, como horários por pessoa, prazo individual ou teste de conhecimento. Não está calculado automaticamente. |

**Medidas:** valor = contagem; % = proporção de 0 a 100; pontos = escala especificada; p.p. = diferença entre percentuais; tempo = segundos, minutos, horas ou dias, com unidade explícita. **Direção:** maior é melhor, menor é melhor ou contextual, quando aumentar ou diminuir isoladamente não indica sucesso.

### Regras comuns

- Sem medição não significa Não. Denominador zero produz **Sem medição**, nunca 0%. Publique numerador, denominador e desconhecidos junto da taxa.
- Campanhas Em andamento e Concluída entram nas taxas observadas. Planejadas, Bloqueadas e Arquivadas ficam fora. Contagem e distribuição de tipos usam campanhas não arquivadas, inclusive planejadas e bloqueadas.
- Uma participação é uma pessoa em uma campanha. A mesma pessoa em três campanhas pode contar três vezes. Só indicadores explicitamente definidos como pessoas únicas deduplicam o colaborador.
- Para eventos de phishing, use participações com entrega confirmada e resultado conhecido do evento. O campo legado `sent` representa entrega confirmada quando `delivered` não existe. Envio registrado não comprova leitura humana.
- Consolide taxas somando numeradores e denominadores compatíveis; não tire a média simples de percentuais de grupos com tamanhos diferentes. A média de índices individuais R02 é uma regra distinta e explícita.
- Compare escopo, versão, janela de observação, dificuldade da campanha e cobertura. Uma redução de cliques com mais resultados desconhecidos não demonstra melhora.
- Metas e limites de amostra são escolhas locais documentadas. O corte de **mais de 50%** abaixo atende ao recorte solicitado; não representa uma faixa oficial de risco.

## 1. Maturidade do programa

Fonte: respostas e resultados versionados do assessment. Responsável sugerido: responsável pelo programa, com revisão das evidências. Apurar a cada avaliação e reavaliação.

| ID / Indicador | Por que coletar | Cálculo / definição | Medida | Direção | Disponibilidade |
|---|---|---|---|---|---|
| M01 · Preenchimento | Saber se o diagnóstico está pronto para revisão. | Questões respondidas ÷ 73 × 100, no questionário atual. | % | Maior é melhor para completar a coleta. | Atual |
| M02 · Conclusão declarada | Mostrar quantas práticas foram declaradas completas. | Contar respostas Sim ou Completo; para percentual, dividir por questões do escopo × 100. Informar preenchimento. Não é a nota ponderada. | Valor; % derivável | Maior é melhor, condicionado a evidências. | Atual na contagem |
| M03 · Pontos por domínio | Preservar a base auditável da nota. | Soma dos pontos conforme a política aprovada; máximos locais 32, 23, 35 e 28. Sem resposta completa, não concluir a pontuação. | Pontos brutos | Maior é melhor no mesmo domínio e regra. | Atual |
| M04 · Nota por domínio | Identificar prioridades nos quatro domínios. | Pontos obtidos ÷ máximo do domínio × 5. | Pontos 0–5 | Maior é melhor, com evidência. | Atual |
| M05 · Nota geral opcional | Resumir o diagnóstico sem ocultar os domínios. | Média das quatro notas ou soma dos pontos ÷ 118 × 5, conforme opção aprovada. Na opção Somente por domínio, não há nota geral. | Pontos 0–5 | Maior é melhor sob a mesma agregação. | Atual |
| M06 · Evolução por domínio | Verificar mudança entre Inicial, Atual e ciclos R1, R2… | Nota posterior − nota anterior, com o mesmo instrumento e critérios. Os pontos de origem estão no histórico; a diferença pode ser apurada à parte. | Diferença em pontos | Maior é melhor; valor negativo pede investigação. | Derivável |

Maturidade mede práticas declaradas e avaliadas do programa. Não equivale a probabilidade de incidente. Faixas locais, escalas e exceções estão no [guia de pontuação](PT-SCORING-AND-INTERPRETATION.md); este catálogo não as modifica.

## 2. Ações e execução do programa

Fonte: tarefas do plano de ação e cronograma. Responsáveis sugeridos: donos das tarefas e coordenação do programa. Revisão semanal ou mensal, conforme o ciclo.

| ID / Indicador | Por que coletar | Cálculo / definição | Medida | Direção | Disponibilidade |
|---|---|---|---|---|---|
| A01 · Conclusão das ações | Acompanhar execução das melhorias. | Ações concluídas ÷ ações no escopo do ciclo × 100; manter o escopo de referência e explicar exclusões. | % | Maior é melhor, com evidência de conclusão. | Derivável |
| A02 · Ações vencidas | Detectar atraso que exige apoio ou decisão. | Ações abertas com prazo anterior à data de corte ÷ ações abertas com prazo definido × 100. Publicar também quantas estão sem prazo. | % e valor | Menor é melhor. | Derivável |
| A03 · Questões reavaliadas após ação | Confirmar que a execução teve revisão do diagnóstico. | Questões com ação concluída e reavaliação posterior ÷ questões com ação concluída × 100; conferir a sequência no histórico. | % | Maior é melhor para fechar a verificação; não garante aumento da nota. | Derivável |
| A04 · Execução do cronograma | Ver se o programa planejado está sendo realizado. | Etapas concluídas ÷ etapas previstas no recorte × 100. Contar folhas: tarefa sem subtarefa ou cada subtarefa, evitando duplicar pai e filho. | % | Maior é melhor; revisar relevância e qualidade. | Derivável |

## 3. Campanhas e eventos de phishing

Fonte: registros manuais de campanha e resultados por participante. Responsável sugerido: operador da campanha, com validação pelo responsável pelo programa. Conferir durante a execução e no fechamento. As contagens de eventos confirmados também estão no detalhe da campanha; um participante pode ter vários eventos.

| ID / Indicador | Por que coletar | Cálculo / definição | Medida | Direção | Disponibilidade |
|---|---|---|---|---|---|
| C01 · Campanhas cadastradas | Entender volume e composição do programa. | Quantidade de campanhas não arquivadas no período. Não significa campanhas executadas. | Valor | Contextual. | Atual |
| C02 · Participação de phishing | Conferir o equilíbrio do planejamento. | Campanhas de phishing não arquivadas ÷ total não arquivado × 100. | % | Contextual; mais phishing não garante mais eficácia. | Atual |
| C03 · Participação de treinamento | Conferir o equilíbrio do planejamento. | Campanhas de treinamento não arquivadas ÷ total não arquivado × 100. | % | Contextual. | Atual |
| C04 · Entregas confirmadas | Conhecer a exposição observada à simulação. | Participações com entrega Sim. O detalhe também informa contagens de abertura, clique, QR, resposta, anexo, macro, dados, reporte e falha. | Valor | Contextual; volume não mede aprendizagem. | Atual |
| C05 · Taxa de entrega | Identificar problemas de distribuição. | Entrega Sim ÷ resultados de entrega conhecidos × 100. | % | Maior é melhor para a qualidade da distribuição. | Atual, detalhe/API |
| C06 · Falha de entrega | Evitar interpretar falha técnica como comportamento. | Falha de entrega Sim ÷ resultados de falha conhecidos × 100. Não é automaticamente 100 − taxa de entrega, pois a cobertura pode diferir. | % e valor | Menor é melhor. | Atual, detalhe/API |
| C07 · Taxa de abertura | Entender alcance observado da mensagem. | Abertura Sim ÷ aberturas conhecidas com entrega confirmada × 100. | % e valor | Contextual; abertura não comprova interação humana nem falha. | Atual |
| C08 · Taxa de cliques | Identificar necessidade de apoio diante de links simulados. | Clique Sim ÷ cliques conhecidos com entrega confirmada × 100. | % e valor | Menor é melhor em simulações comparáveis. | Atual |
| C09 · Taxa de reportes | Acompanhar uso do canal de reporte. | Reporte Sim ÷ reportes conhecidos com entrega confirmada × 100. | % e valor | Maior é melhor, preservando a qualidade da triagem. | Atual |
| C10 · Leitura de QR simulado | Identificar exposição a QR codes em campanhas. | QR lido Sim ÷ leituras de QR conhecidas com entrega confirmada × 100. Aplicar apenas a cenários pertinentes. | % e valor | Menor é melhor no cenário simulado. | Atual, detalhe/API |
| C11 · Resposta à mensagem | Avaliar interação por resposta ao remetente simulado. | Respondeu Sim ÷ respostas conhecidas com entrega confirmada × 100. | % e valor | Menor é melhor quando responder é o comportamento simulado de exposição. | Atual, detalhe/API |
| C12 · Abertura de anexo | Orientar apoio para manipulação de anexos simulados. | Anexo aberto Sim ÷ resultados de anexo conhecidos com entrega confirmada × 100. | % e valor | Menor é melhor no cenário simulado. | Atual, detalhe/API |
| C13 · Habilitação de macro | Identificar exposição simulada com execução adicional. | Macro habilitada Sim ÷ resultados de macro conhecidos com entrega confirmada × 100. Não usar somente quem abriu anexo como denominador sem renomear a medida. | % e valor | Menor é melhor. | Atual, detalhe/API |
| C14 · Informação de dados | Identificar interação simulada que exige apoio prioritário. | Informou dados Sim ÷ resultados conhecidos desse evento com entrega confirmada × 100. Não coletar senhas reais para produzir a métrica. | % e valor | Menor é melhor. | Atual, detalhe/API |

Não some eventos para obter pessoas afetadas. Uma pessoa que clicou, informou dados e reportou continua sendo uma pessoa. Ferramentas de inspeção podem interferir em eventos: valide a origem e as limitações antes de atribuir comportamento humano. Os registros atuais são manuais, sem envio ou integração automática.

## 4. Treinamento e aprendizagem

Fonte atual: cadastro de participantes por campanha e conclusão Sim/Não/Sem medição. Para prazos, tempos e aprendizagem, definir coleta adicional. Responsáveis sugeridos: coordenação de treinamentos e responsáveis pelas áreas. Apurar por turma e no fechamento do período.

| ID / Indicador | Por que coletar | Cálculo / definição | Medida | Direção | Disponibilidade |
|---|---|---|---|---|---|
| T01 · Participações cadastradas | Entender o público atribuído aos treinamentos. | Quantidade de participações em campanhas de treinamento medidas; não deduplica pessoas entre campanhas. | Valor | Contextual. | Atual |
| T02 · Conclusões confirmadas | Conhecer o volume de participação registrada. | Participações com conclusão Sim. | Valor | Maior é melhor em um mesmo público atribuído. | Atual |
| T03 · Taxa de conclusão | Detectar barreiras à participação. | Conclusão Sim ÷ conclusões conhecidas × 100. Não prova aprendizagem. | % | Maior é melhor, observando qualidade e cobertura. | Atual |
| T04 · Não conclusão confirmada | Dimensionar apoio e reagendamento. | Conclusão Não ÷ conclusões conhecidas × 100. Não incluir Sem medição como Não. | % e valor | Menor é melhor. | Derivável; contagem atual no detalhe |
| T05 · Conclusão no prazo | Verificar se a formação ocorre no momento necessário. | Participações concluídas até o prazo ÷ participações com prazo vencido e resultado temporal conhecido × 100. | % | Maior é melhor. | Nova coleta: prazo e conclusão por pessoa |
| T06 · Tempo até conclusão | Identificar dificuldades de acesso ou adequação da carga. | Mediana de conclusão − atribuição, entre conclusões com horários válidos; informar não concluídos à parte. | Tempo | Contextual; terminar rápido demais pode indicar participação superficial. | Nova coleta: horários por pessoa |

## 5. Índices e rankings locais

Fonte: taxas observadas do período; responsável sugerido: analista do programa. Revisão mensal ou por ciclo. A fórmula vigente é `sapo-operational-risk-v1`; não há faixas oficiais de baixo/médio/alto.

| ID / Indicador | Por que coletar | Cálculo / definição | Medida | Direção | Disponibilidade |
|---|---|---|---|---|---|
| R01 · Índice individual de risco operacional | Combinar três sinais para priorizar apoio. | (Cliques% + 100 − reportes% + 100 − conclusão%) ÷ 3. Exige as três taxas conhecidas para a pessoa. | Pontos 0–100 | Menor é melhor nesta regra local. | Atual |
| R02 · Índice da empresa | Acompanhar os indivíduos com medição completa. | Média dos índices individuais conhecidos; nunca preencher pessoas sem índice com zero. | Pontos 0–100 | Menor é melhor, com cobertura e composição comparáveis. | Atual |
| R03 · Cobertura do índice | Explicitar quem está representado no resumo. | Pessoas com índice ÷ pessoas incluídas no conjunto consultado × 100; o painel informa as duas contagens. | % | Maior é melhor para representatividade da coleta. | Derivável das contagens atuais |
| R04 · Desempenho de phishing | Acompanhar dimensões positivas no ranking de pessoa ou setor. | (100 − cliques% + reportes%) ÷ 2, exigindo as duas taxas. No setor, somar observações de cada evento antes de calcular. | Pontos 0–100 | Maior é melhor; não comparar amostras distintas sem contexto. | Atual |
| R05 · Desempenho de treinamento | Localizar necessidades de participação por pessoa ou setor. | Taxa de conclusão do grupo, com numerador e denominador. | % | Maior é melhor. | Atual |

Esses índices não são probabilidade de incidente, certificação de competência ou base automática de sanção. Não alteram a nota de maturidade. Veja [interpretação do risco](PT-RISK-INTERPRETATION.md).

## 6. Qualidade e alcance da medição

Fonte: resultados conhecidos, participações e cadastro de colaboradores. Responsável sugerido: responsável pelos dados. Conferir em todo fechamento e sempre que mudar a fonte.

| ID / Indicador | Por que coletar | Cálculo / definição | Medida | Direção | Disponibilidade |
|---|---|---|---|---|---|
| Q01 · Cobertura por evento | Saber se uma taxa representa o público elegível. | Resultados conhecidos do evento ÷ participações elegíveis × 100. Para clique/reporte, elegíveis têm entrega confirmada; para conclusão, são inscritos no treinamento medido. | % | Maior é melhor. | Derivável |
| Q02 · Resultados desconhecidos | Identificar falhas de coleta e reconciliação. | Elegíveis sem resultado ÷ elegíveis × 100, por evento e janela. | % e valor | Menor é melhor, sem inventar Não. | Derivável |
| Q03 · Alcance em pessoas únicas | Saber se o programa cobre a população pretendida. | Pessoas elegíveis alcançadas ao menos uma vez ÷ pessoas elegíveis do recorte × 100. Phishing exige entrega; treinamento usa atribuição, com conclusão separada. | % e valor | Maior é melhor em um público definido. | Derivável se o cadastro reproduz o público do período; caso contrário, exige histórico |

## 7. Indicadores adicionais propostos

As medidas abaixo ampliam a análise. **Não estão nos painéis atuais.** Fonte, campos e critérios adicionais precisam ser validados antes de uso. Responsável sugerido: coordenação do programa com a equipe de reporte e dados. Apurar por campanha e consolidar por mês/trimestre apenas quando houver comparabilidade.

| ID / Indicador | Por que coletar | Cálculo / definição | Medida | Direção | Disponibilidade |
|---|---|---|---|---|---|
| N01 · Tempo até o primeiro reporte | Avaliar quão cedo o canal pode alertar a equipe. | Primeiro reporte válido da campanha − primeira entrega confirmada da campanha, em horários reais. | Tempo | Menor é melhor, com público, horário e janela comparáveis. | Nova coleta |
| N02 · Tempo individual para reportar | Evitar que só o participante mais rápido represente toda a campanha. | Mediana dos tempos primeiro reporte válido da pessoa − sua primeira entrega na campanha. Informar também a taxa de reporte. | Tempo | Menor é melhor entre reportantes comparáveis. | Nova coleta |
| N03 · Reporte antes da interação | Verificar se o alerta precede a exposição simulada. | Pessoas com reporte anterior à primeira interação de exposição ÷ pessoas que reportaram e têm sequência temporal conhecida × 100. | % | Maior é melhor. | Nova coleta |
| N04 · Pessoas afetadas por área | Localizar necessidade de apoio sem somar eventos da mesma pessoa. | Pessoas únicas com ao menos uma interação de exposição ÷ pessoas únicas com resultado composto conhecido e entrega na área × 100, por campanha. | % e valor | Menor é melhor, com cobertura explícita. | Derivável |
| N05 · Áreas com mais de 50% afetados | Priorizar áreas com concentração de exposição observada. | Contar áreas cuja taxa N04 seja estritamente maior que 50%, publicando afetados, conhecidos e elegíveis por área. | Valor | Menor é melhor com as mesmas áreas e qualidade. | Derivável |
| N06 · Proporção de áreas acima de 50% | Acompanhar alcance da concentração entre áreas avaliáveis. | Áreas N05 ÷ áreas com denominador N04 positivo × 100. Informar áreas sem medição separadamente. | % | Menor é melhor, com composição e cobertura estáveis. | Derivável |
| N07 · Recorrência de exposição | Orientar apoio continuado em vez de repetir ações genéricas. | Pessoas com exposição em pelo menos duas campanhas ÷ pessoas com resultado composto conhecido em pelo menos duas campanhas comparáveis × 100, na janela definida. | % | Menor é melhor. | Derivável |
| N08 · Recorrência de não conclusão | Identificar obstáculos persistentes à participação. | Pessoas com conclusão Não em pelo menos dois treinamentos ÷ pessoas com conclusão conhecida em pelo menos dois treinamentos comparáveis × 100. | % | Menor é melhor; não equivale a atraso sem prazo individual. | Derivável |
| N09 · Ganho de conhecimento | Distinguir participação de aprendizagem observada. | Média de nota pós − nota pré, em percentual, apenas entre pares válidos da mesma pessoa, escala e instrumento comparável. | p.p. | Maior é melhor; não prova efeito causal isoladamente. | Nova coleta: testes pré/pós |
| N10 · Retenção de conhecimento | Verificar o que permanece após o treinamento. | Média de nota na revisão posterior − nota pós imediata, entre pares válidos; fixar intervalo de revisão. | p.p. | Maior é melhor para manter o nível; queda negativa indica perda observada. | Nova coleta: teste posterior |

### Tempo até o primeiro reporte: ficha de coleta

Registrar campanha, pessoa por identificador estável, `delivered_at`, `reported_at`, origem e horário de encerramento da observação. Usar horários com fuso e base comum, preferencialmente UTC, preservando o fuso de apresentação. A data da campanha e o Sim/Não de reporte **não permitem calcular minutos ou horas**.

Um reporte válido deve pertencer à campanha, ter entrega confirmada e ocorrer após a entrega da própria pessoa e antes do encerramento. Deduplicar reportes por pessoa/campanha. Ignorar registros de teste e eventos automáticos conforme regra de validação documentada. A campanha tem N01 calculado uma única vez; N02 considera os reportantes individuais. Se o início real da exposição não for conhecido, N01 fica Sem medição.

Sem reporte ao fim da janela, registrar **Nenhum reporte observado em X horas**, com cobertura da coleta; não usar zero nem duração infinita. Um reporte sem horário pode confirmar C09, mas não comprova N01 ou N02. Não imputar duração para quem não reportou. Campanhas com poucas pessoas ou entregas escalonadas exigem contexto adicional. N03 também precisa do horário da primeira interação; quem reportou e tem ausência de interação confirmada até o fim da janela conta no numerador, enquanto sequência desconhecida fica fora do denominador.

### Áreas com mais de 50%: definição verificável

Neste catálogo, **afetada** significa pessoa com ao menos um evento simulado de exposição: clique, leitura de QR, resposta, abertura de anexo, habilitação de macro ou informação de dados. Abertura de e-mail e reporte isolados não entram. Não significa vítima de incidente real. Se o programa escolher outro conjunto, registrar nova versão antes da comparação.

Na campanha, usar o setor preservado na participação, não o cadastro atual. Deduplicar por pessoa dentro do setor. O resultado composto é conhecido quando existe algum evento de exposição Sim, ou quando **todos os eventos aplicáveis** foram confirmados como Não. Um evento não aplicável requer decisão explícita sobre o cenário; campo vazio não significa Não nem Não aplicável. Sem Sim e com evento aplicável desconhecido, classificar como desconhecido.

O denominador N04 é afetados + não afetados conhecidos entre pessoas com entrega confirmada. A cobertura é esse denominador ÷ pessoas únicas com entrega confirmada da área. Publicar a cobertura evita que poucas observações deem aparência de certeza. Para consolidar várias campanhas, definir um setor de referência por pessoa e uma regra para transferências; não somar diretamente os setores históricos.

**Exemplo fictício:** Área A tem 10 pessoas com entrega, 8 resultados conhecidos e 5 afetados. N04 = 5/8 = 62,5%, cobertura = 8/10 = 80%. Entra em N05 **entre os observados**, embora 5/10 = 50% não prove que mais da metade de todos os expostos foi afetada. Área B tem 4/8 = 50% e não entra. Área C não tem resultados conhecidos: Sem medição, não zero. N05 = 1 área; N06 = 1/2 = 50% entre áreas avaliáveis. Sempre mostrar também a área C e os desconhecidos.

Definir localmente uma amostra mínima e uma cobertura aceitável antes de usar o corte para decisões. Caso a gestão queira afirmar “mais de 50% de todo o público exposto”, exigir dados completos ou demonstrar que afetados confirmados ÷ todos os expostos > 50%; não trocar o denominador silenciosamente.

### Recorrência e conhecimento

Fixar uma janela, como o trimestre escolhido pela empresa, sem tratar esse exemplo como obrigação do framework. Contar no máximo uma ocorrência por pessoa/campanha. Em N07, usar o mesmo resultado composto de N04 e apresentar quantas pessoas não tiveram duas observações conhecidas. Em N08, Não precisa ser confirmado; Sem medição não é reincidência. Não deduzir intenção, negligência ou sanção desses números.

N09 e N10 exigem instrumento revisado, escala equivalente, pares válidos e o número de ausentes. Pré de 40% e pós de 70% representam **+30 p.p.**, não +30%. Pós de 70% e revisão de 60% representam −10 p.p. Comparar apenas pessoas com pares pode introduzir viés; informar cobertura e não atribuir toda mudança ao treinamento.

## Ficha mínima para cada indicador escolhido

| Campo | O que registrar |
|---|---|
| Identificação | ID, nome, versão, objetivo e decisão que pretende apoiar. |
| Definição | Fórmula, unidade, direção, numerador, denominador, deduplicação e elegibilidade. |
| Coleta | Sistema/fonte, campos exigidos, responsável, frequência, fuso e data de corte. |
| Contexto | Público, setor de referência, cenário, período e janela de observação. |
| Qualidade | Positivos, negativos, desconhecidos, cobertura, amostra e limitações. |
| Meta local | Linha-base, meta justificada e responsável pela aprovação; Contextual pode não precisar de meta numérica. |
| Acompanhamento | Resultado anterior/atual, decisão, ação, dono e data da próxima revisão. |

## Exemplo de leitura e decisão

Em uma campanha fictícia, o primeiro reporte ocorre 7 minutos após a primeira entrega, mas só 2 de 50 pessoas reportaram. O tempo N01 foi baixo; a taxa de reporte e sua cobertura continuam necessárias. Outra campanha tem primeiro reporte em 12 minutos e 30 reportantes entre 50 resultados conhecidos. O primeiro tempo isolado não permite dizer qual programa é mais eficaz.

Comece acompanhando os quatro domínios, ações vencidas, cliques, reportes, conclusão e cobertura. Acrescente tempo de reporte, concentração por área e recorrência quando houver dados confiáveis. Cada decisão deve ligar diagnóstico, ação e próxima medição, com cuidado ao divulgar grupos pequenos ou identificações individuais.

Continue em [revisão e próximo ciclo](PT-PROGRAM-REVIEW.md) e [planejamento anual](PT-PROGRAM-PLANNING.md). Este documento não altera fórmulas existentes, banco de dados, metas ou registros da instalação.
