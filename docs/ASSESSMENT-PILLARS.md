# Os três pilares do Assessment no SAPO

O Assessment é o diagnóstico que orienta o programa de conscientização em Segurança da Informação. Ele reúne três perspectivas: **maturidade do programa, conhecimento dos colaboradores e comportamento diante de situações de risco**. Cada perspectiva responde a uma pergunta diferente e deve preservar suas próprias evidências e critérios.

Este documento explica os conceitos descritos no framework SAPO e sua aplicação no produto. É documentação explicativa da aplicação; não publica uma metodologia oficial, pesos, faixas ou questionários adicionais. A fonte é o snapshot do repositório `Vinicitos/sapo_security_awareness`, commit `16eba6c21e3af87ead9e9ba8c20c3b0d4a46c543`, preservado na Biblioteca. Consulte [FRAMEWORK.md](FRAMEWORK.md).

| Pilar | Pergunta central | Quem ou o que é avaliado | Situação na aplicação |
|---|---|---|---|
| Maturidade | O programa tem estrutura e práticas para funcionar continuamente? | Time responsável, processos e organização do programa | Questionário de referência, evidências, revisão, resultado local e ações disponíveis |
| Conhecimento | O que os colaboradores compreendem e onde existem lacunas? | Conhecimento do público do programa | Coleta e métricas ainda planejadas |
| Comportamento | Como as pessoas agem diante de situações de risco? | Respostas observadas em exercícios controlados | Simulações e consolidação ainda planejadas |

## 1. Maturidade: capacidade de sustentar o programa

Maturidade examina a estrutura, os processos e as práticas do time responsável pela conscientização. Ajuda a identificar o que já está estabelecido, o que funciona parcialmente e o que precisa ser organizado para manter o programa ao longo do tempo.

Na aplicação, o questionário de referência contém **73 perguntas em quatro domínios**, além de quatro campos opcionais de observações. O catálogo foi extraído da planilha; suas fórmulas não são executadas. As opções variam por pergunta e devem ser respondidas conforme o contexto da empresa.

Um preenchimento útil registra a resposta e uma evidência verificável: por exemplo, um procedimento, um registro de revisão ou um plano aprovado. Esses exemplos orientam o registro e não são novos critérios oficiais. Uma declaração sem evidência tem utilidade para iniciar a conversa, mas a existência de um texto no formulário não comprova que a prática funciona.

O fluxo é: preencher e salvar → enviar para revisão → revisar os critérios e aprovar uma política local → concluir e preservar o resultado. Todas as perguntas precisam estar respondidas. A aprovação local não transforma o catálogo em framework oficial; aplicabilidade, referências a fornecedores e ausência de regra para N/A precisam ser consideradas antes da conclusão. O resultado conserva as respostas, evidências e regras utilizadas. Consulte [ASSESSMENT.md](ASSESSMENT.md) e [METHODOLOGY-REVIEW.md](METHODOLOGY-REVIEW.md).

O diagnóstico pode originar ações com responsável, prioridade, prazo e evidência. Concluir uma ação não altera automaticamente a resposta ou o resultado de um ciclo encerrado. Uma nova avaliação é necessária para registrar a evolução.

## 2. Conhecimento: compreensão dos colaboradores

Conhecimento identifica o que as pessoas sabem sobre os temas de segurança relevantes para seu trabalho. O diagnóstico permite escolher conteúdos e públicos com base em lacunas, em vez de distribuir o mesmo treinamento sem considerar necessidades diferentes.

Para implementar esse pilar, será necessário definir e revisar um instrumento próprio: temas, perguntas, respostas esperadas, público, critérios de correção, versão e condições de aplicação. Esse instrumento não deve ser deduzido das perguntas de maturidade, que avaliam outra dimensão.

Como orientação de planejamento, uma avaliação de conhecimento poderá explorar o reconhecimento de mensagens suspeitas, os canais de comunicação de incidentes e decisões em cenários do cotidiano. São exemplos de temas, não um questionário oficial já publicado. O instrumento deve ser aprovado antes de gerar resultados usados pela empresa.

Será necessário registrar também quem foi convidado, quem respondeu e a cobertura por tema. Comparações entre avaliações exigem instrumentos e condições compatíveis; uma mudança nas perguntas pode afetar o resultado. Participação e conclusão de treinamento indicam alcance, mas não demonstram, sozinhas, compreensão ou retenção.

**Hoje:** o SAPO permite planejar temas, público, atividades e indicadores, mas não aplica testes de conhecimento nem calcula resultados desse pilar. Uma meta cadastrada no planejamento ainda não é uma medição.

## 3. Comportamento: ações observadas

Comportamento examina o que as pessoas fazem diante de situações de risco. Saber reconhecer um conceito em um questionário e agir adequadamente numa situação concreta são dimensões relacionadas, mas distintas.

O framework descreve **três simulações de phishing com abordagens diferentes** na frente comportamental do Assessment. O snapshot examinado ainda não detalha cenários, condições de execução, denominadores, critérios de consolidação ou faixas. Esses pontos precisam ser definidos antes da implementação e do uso de indicadores.

Como orientação para uma futura especificação, cada exercício deverá registrar seu objetivo, público, cenário, período, eventos coletados e critérios de interpretação. Entrega, interação, comunicação de suspeita e outros eventos precisam de definições próprias; um evento isolado não deve ser interpretado automaticamente como medida completa de risco humano. Diferenças entre cenários e públicos também afetam a comparação.

**Hoje:** o SAPO não executa simulações, não envia campanhas e não importa resultados de GoPhish. A integração é uma fase futura. Nenhum resultado comportamental é inferido a partir das respostas de maturidade.

## Como os pilares orientam o programa

Os três pilares oferecem diagnósticos complementares. Uma empresa pode ter processos formalizados e ainda apresentar lacunas de conhecimento; também pode ter boas respostas num teste e dificuldades em reconhecer uma mensagem no dia a dia. O planejamento deve relacionar cada necessidade ao público, ao tema e à ação adequada.

Exemplo ilustrativo, sem dados reais:

| Achado | Decisão de planejamento | Evidência ou indicador a definir |
|---|---|---|
| Prática de conscientização pouco formalizada | Organizar responsáveis e rotina de revisão | Documento e registros de acompanhamento |
| Dificuldade de compreender um tema | Preparar atividade para o público identificado | Cobertura e resultado de instrumento revisado |
| Dificuldade observada num exercício | Rever comunicação e atividades para o cenário | Eventos definidos e comparação compatível |

O ciclo conceitual é **Assessment → Planejamento → Execução → Avaliação → Evolução → novo Assessment**. O guia operacional também prevê alinhamento, configurações iniciais e linha-base. Antes de automatizar essas etapas, precisamos detalhar quando e como as medições serão realizadas; sua posição no guia não estabelece por si só transições obrigatórias no sistema.

Não existe uma fórmula aprovada que combine os três pilares em uma nota única. O score local de maturidade não representa o conhecimento dos colaboradores, o comportamento da empresa ou um índice de risco humano. Manter os resultados separados permite interpretar suas limitações e tomar decisões com mais clareza.

## Próximos passos metodológicos

1. Revisar a aplicabilidade e consolidar os critérios de maturidade, incluindo eventual tratamento de N/A.
2. Definir e aprovar o instrumento de conhecimento e sua cobertura.
3. Especificar as três simulações, seus cenários, eventos, condições e indicadores.
4. Relacionar cada achado a ações e materiais com origem e versão preservadas.
5. Definir comparações entre ciclos, considerando mudanças de público, instrumento e cenário.

O planejamento já disponível é explicado em [PLANNING.md](PLANNING.md). O escopo e a sequência de evolução estão em [PRODUCT.md](PRODUCT.md) e [ROADMAP.md](ROADMAP.md).
