# Fase inicial: avaliação de maturidade

## Escopo ativo

A aplicação está concentrada na categoria **Avaliação de maturidade**, com questionário e subcategorias **Resultados**, **Plano de ação** e **Evolução**, além da **Biblioteca do framework**. Esta decisão substitui o escopo operacional mais amplo documentado nas entregas anteriores.

A primeira conta administrativa e a empresa continuam sendo criadas na instalação vazia. Em uma instalação já configurada, usa-se o login existente; recuperação da senha continua pelo console local. Cadastro adicional, aprovação de usuários e gestão de pessoas estão pausados junto aos demais módulos.

## Percurso

1. Entrar ou configurar a primeira conta.
2. Iniciar o questionário de 73 perguntas, distribuídas em quatro domínios.
3. Responder, registrar evidências opcionais e salvar. A biblioteca e a troca de idioma preservam o formulário aberto.
4. Com todas as respostas salvas, **Ver resultado** envia a avaliação e abre a visão geral. A navegação para resultados também é liberada após todas as respostas estarem salvas; respostas ainda não salvas bloqueiam essa navegação.
5. Consultar o diagnóstico descritivo, revisar/aprovar os critérios locais de cálculo e concluir para preservar a pontuação por domínio e, se escolhida, geral.

A contagem de práticas declaradas completas descreve respostas Sim/Completo; não representa uma nota. A pontuação mantém as regras versionadas já existentes e a aprovação explícita. O PDF enviado apresenta o propósito do framework, mas não estabelece um algoritmo de pontuação. Nenhuma nova escala, peso ou faixa foi criada nesta alteração.

## Funções pausadas

Pessoas/setores, CSV, contas adicionais, planejamento, cronograma, campanhas, conhecimento/comportamento, risco humano, comportamentos positivos, regras operacionais, novos ciclos estão desativados. Não aparecem na navegação, não são carregados pelo frontend e suas rotas de API retornam 404 (`feature_disabled`). Links antigos dessas áreas abrem a avaliação. Dados e migrations foram preservados, sem reset ou exclusão.

O backend usa `MATURITY_ONLY=true` por padrão. `false` serve exclusivamente à verificação de regressão das capacidades anteriores; a interface atual permanece reduzida. Os testes de operações usam esse perfil em instalação descartável para verificar a recuperação de dados históricos. A migration 0010 acrescenta metadados de geração e o histórico de reavaliações, sem alterar as respostas existentes.

A consulta ao resultado, diagnóstico e critérios verifica no servidor que todas as perguntas daquela avaliação estão respondidas. A empresa é conferida antes dessa verificação. A biblioteca permanece disponível antes de concluir o questionário.

## Interface

Bento Grid com cards de proporções diferentes: introdução ampla em verde escuro, contexto em verde lima, quatro cards de domínio e um card de biblioteca. Resultados usam o mesmo sistema, com números provenientes das respostas e da política preservada. Sem gradientes, sombras decorativas ou fontes remotas. Navegação lateral com subcategorias de maturidade e menu compacto no celular. Formulário com opções de resposta, indicadores de salvamento e barra de ações fixa. PT/EN em toda a experiência.


## Diagnóstico → tarefas → reavaliação

Ao enviar as 73 respostas, o servidor gera uma tarefa para cada resposta diferente de Sim/Completo. Cada tarefa preserva a pergunta, resposta e revisão que a originaram. A geração é transacional e idempotente: uma tarefa por questão, sem sobrescrever tarefas ou edições anteriores. Avaliações já enviadas recebem as sugestões faltantes ao carregar o módulo. Requisições GET não gravam dados.

As 73 sugestões em `action_templates.json`, versão `local-actions-v1`, são textos locais editáveis; não são procedimentos oficiais publicados pelo framework. O título indica uma prática a implementar ou aperfeiçoar. Prioridade inicial média é um valor administrativo padrão, não um cálculo de risco. Responsável fica A definir e prazo vazio. Referências a fornecedores nas perguntas originais são preservadas; as tarefas técnicas pedem revisão da ferramenta existente e não exigem aquisição de produto. A orientação geral do ciclo de vida é preservada com versão e hash; não é um procedimento individual da tarefa.

Concluir exige evidência. Em seguida aparece a própria questão para uma nova resposta, com evidência obrigatória. A conclusão da tarefa, por si só, não muda a nota. É possível reavaliar depois, no botão da tarefa concluída. Reavaliações aceitam melhoria, estabilidade ou regressão; cada registro guarda valor anterior, novo valor, autor, evidência e data. Não há API de edição/exclusão de eventos. Revisão otimista rejeita salvamentos ou reenvios desatualizados. A tarefa pode ser reaberta manualmente, sem apagar o histórico.

Resultados apresenta o gráfico de teia com os quatro domínios normalizados de 0 a 5, somente após aprovação dos critérios e preservação do resultado. Evolução apresenta gráficos de linha por domínio, da avaliação inicial até cada reavaliação, utilizando exatamente a política preservada. O resultado original, seu hash e as respostas iniciais continuam intactos. Antes da aprovação, as tarefas e o histórico funcionam, mas a interface não inventa pontuações.

PT/EN traduz os títulos automáticos e as perguntas; textos editados pela empresa e suas evidências permanecem como escritos. Formulários abertos persistem entre as áreas e a biblioteca; aviso de rascunho e bloqueio de saída evitam perder edições.

## Ajuste visual e terminologia neutra

Resultados apresenta o gráfico de teia e os quatro cards de domínio lado a lado no desktop; em telas menores os cards ficam abaixo, sem comprimir o gráfico. Os subitens da avaliação são contextuais: aparecem na área de maturidade e ficam ocultos na biblioteca. Clicar na categoria abre o questionário e revela seus subitens.

A apresentação `vendor-neutral-v1` substitui referências comerciais nas questões 3.1, 3.1.1, 3.1.2, 3.1.3, 3.2.6, 3.4, 3.4.1 e 3.4.3 por indicadores, automação e gestão de participantes/grupos. Português e inglês usam o mesmo sentido. A adaptação editorial fica em `wording.py`; o catálogo fonte não é reescrito. São mantidos os 73 códigos, opções, respostas e evidências. Políticas já aprovadas e resultados históricos não mudam; novas propostas identificam a versão editorial e usam a redação neutra. Nenhuma fórmula, peso ou faixa foi alterada.


## Plano de ação legível e evolução em linhas

Tarefas agrupadas por domínio, com cabeçalho de seção, código, resposta que originou a tarefa, responsável, prazo e prioridade. Fundos e bordas distinguem A fazer (areia), Em andamento (azul), Concluída (verde) e Cancelada (cinza); os textos de status também ficam visíveis. Busca por título/código/responsável e filtros por domínio/status reduzem a lista. Contadores de status permitem filtrar e o progresso usa tarefas ativas, excluindo canceladas do denominador. Descrição, questão, evidência e material de apoio ficam nos detalhes da tarefa.

Evolução usa quatro gráficos de linha, um por domínio. O primeiro ponto é a avaliação inicial e cada R1/R2/... corresponde a uma reavaliação registrada. O eixo horizontal é a sequência de registros, não a distância entre datas; as datas reais aparecem no ponto e na tabela acessível. Nenhuma data anterior à preservação do resultado é inventada para a linha-base. Sem reavaliações, exibe um ponto e explica que ainda não há tendência. Antes de aprovar/preservar os critérios, nenhum gráfico de pontuação é criado.

A API reconstrói cada ponto a partir dos inputs imutáveis do resultado e aplica os eventos na ordem de registro, com a política preservada. Melhoria, estabilidade e regressão são mostradas sem suavização ou pontos fictícios. O resultado inicial e os eventos não são reescritos. Não há mudança de esquema.

## Ampliação: público das campanhas

Campanhas de conscientização está ativa após respostas completas: importação/lista de colaboradores, painéis de resultados, risco operacional, cronograma anual e registros manuais de phishing/treinamento. Isso substitui a restrição anterior a toda área de campanhas; demais operações seguem pausadas. Regras e limites: [CAMPAIGN-DASHBOARDS.md](CAMPAIGN-DASHBOARDS.md). Modelo e validações: [CAMPAIGN-PARTICIPANTS.md](CAMPAIGN-PARTICIPANTS.md).
