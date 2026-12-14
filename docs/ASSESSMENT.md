# Metodologia do Assessment
A planilha é fonte para perguntas e critérios, não um motor de execução. A extração de referência é gerada a partir do anexo da conversa; ver references/assessment-source.json e assessment-inventory.md. Ela não é automaticamente um framework publicado.

## Processo de migração
1. Inventariar abas, perguntas, listas, validações e referências de cálculo.
2. Separar cadastro de empresa, catálogo, respostas, resultados e plano de ação.
3. Formalizar cada regra: descrição, entradas, escala, pesos, N/A, pendências, agregação, arredondamento e exemplo aprovado, com aba/célula de origem.
4. Validar casos representativos com o dono da metodologia; divergências não devem ser resolvidas por suposição.
5. Importar catálogo sanitizado em framework em rascunho; publicar apenas após revisão.
6. Implementar política versionada em serviço puro e testar resultados esperados independentemente de Excel.

## Catálogo de referência entregue
O XML original contém validações x14 que openpyxl não expôs. Extraímos esses intervalos diretamente: Lista A2:A6 para perguntas principais e Lista B2:B3 para subperguntas. O catálogo tem 73 perguntas em quatro domínios (20, 14, 23 e 16) e quatro campos de observações. A contagem inicial de 77 itens numerados incluía as observações; não era uma contagem de perguntas.

Importador python -m app.modules.maturity.seed cria versão source-v1 com status reference, sem respostas, empresa original ou ações preenchidas. Repetir a importação não altera o catálogo existente. catalog.json no pacote backend é o snapshot desta versão; mudanças de texto/opções deverão ser revisadas e gerar versão nova. Perguntas com KnowBe4 preservam o texto de origem, sem assumir adaptação aprovada.

Workflow local: draft → in_progress → awaiting_review → completed. Envio exige todas as perguntas respondidas, não exige observações e bloqueia mudanças. O envio sozinho não aprova critérios: a conclusão exige uma política local escolhida pelo administrador.

## Fundação de cálculo
weighted_mean é um exemplo genérico, não a metodologia oficial do arquivo. Usa Decimal, pesos positivos e valores finitos. Lista vazia retorna None, nunca zero. Não possui rota de score nem seed oficial. Escalas, faixas de maturidade, pesos por domínio e tratamento de respostas não aplicáveis ainda precisam ser confirmados.

Score geral e por domínio deverão registrar numerador/denominador e cobertura. Ausência de resposta não significa resposta negativa; N/A precisa de política explícita. Arredondamento apenas na apresentação até decisão validada. Resultado encerrado preservará versão do framework, política e entradas relevantes.

Revisão detalhada: [METHODOLOGY-REVIEW.md](METHODOLOGY-REVIEW.md). Serviço puro `review_calculation` calcula a proposta source-review-v1 usando máximos reais do catálogo, com faixas propostas e sem score parcial ou geral. Não é exposto como pontuação. Os testes validam aritmética; publicação depende de decisões registradas.

Diagnóstico qualitativo usa as respostas salvas, identifica a revisão e separa ausência de resposta de conclusão declarada. A empresa pode planejar uma ação para um ponto respondido que precise de revisão. A ação preserva resposta/revisão e Markdown/commit/hash, permite responsável/prazo/status/evidência, exige evidência para concluir e não altera respostas automaticamente. Um ponto admite uma ação nesta fatia; tarefas múltiplas e histórico completo de edições ficam para evolução posterior.

## Rastreabilidade
Extração sanitizada preserva textos estáticos de catálogo e coordenadas; fórmulas não são copiadas para execução. Dados preenchidos de empresa, respondentes e respostas não serão usados como dados padrão. Não publicar o XLSX original em Git. Não inserir nomes de cliente no produto.

## Apresentação PT/EN
O questionário tem tradução de apresentação dos 73 textos e descrições em frontend/src/questions-en.ts, ligada aos códigos da fonte. Domínios e opções têm rótulos traduzidos. Trocar idioma nunca altera IDs, respostas armazenadas, evidências, observações ou regras. Referências de células continuam como nomes originais da planilha. A tradução não é aprovação metodológica; inclusive divergências originais entre texto e descrição são preservadas (por exemplo 4.4).

## Aprovação local e conclusão na v1

GET maturity-policy/proposal apresenta escalas, limites inclusivos, máximos e hash da proposta. POST maturity-policy exige o mesmo hash, confirmação de revisão/aplicabilidade e agregação explícita (none/equal_domains/by_points). A política recebe versão, SHA-256, administrador e horário. Não existe rota para editar uma política aprovada e `source-v1` mantém status reference.

POST assessments/{id}/complete exige awaiting_review, revisão atual e política da empresa/framework. Calcula todos os domínios com frações/Decimal, armazena entradas/evidências/notas, critérios, resultado e responsável/horário. A revisão avança, respostas ficam bloqueadas e chamadas repetidas da mesma conclusão são idempotentes. Leitura verifica integridade. Nova política não recalcula o resultado anterior.

Agregação: none não produz geral; equal_domains faz média dos quatro scores; by_points divide soma de pontos pela soma dos máximos e multiplica por 5. Não há faixa geral. Precisão preservada, arredondamento de apresentação em até duas casas. Novo ciclo inicia vazio e mantém os anteriores acessíveis no diagnóstico.

## Guia prático de pontuação

[Como medir, pontuar e interpretar os resultados](PT-SCORING-AND-INTERPRETATION.md) · [English](EN-SCORING-AND-INTERPRETATION.md). Explica o cálculo implementado e a leitura dos resultados com exemplos, distinguindo proposta local e metodologia oficial.

## Consulta das perguntas

O questionário completo pode ser consultado fora da aplicação: [Português](PT-MATURITY-QUESTIONS.md) · [English](EN-MATURITY-QUESTIONS.md). As tabelas acompanham a apresentação neutra atual e preservam descrições e opções por código, sem criar pesos ou critérios novos.

## Documentação complementar

[Os três pilares do Assessment](ASSESSMENT-PILLARS.md) explica maturidade, conhecimento e comportamento. [Demonstração preenchida](DEMO.md) permite explorar os fluxos com dados fictícios em uma instalação separada.
