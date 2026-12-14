# Acompanhamento do programa

**Escopo atual:** avaliação de maturidade, resultados e biblioteca. As capacidades adicionais descritas neste documento estão pausadas. Consulte [MATURITY-FIRST.md](MATURITY-FIRST.md).


A aplicação agora registra as áreas operacionais presentes na planilha de conscientização: campanhas, cronograma, comportamentos positivos, resultados por tema e avaliações de risco. Os registros são da empresa local, com edição concorrente por revisão e arquivamento pelo status. Criar registros não envia mensagens nem executa macros.

## Campanhas e indicadores

Em Campanhas de phishing ou Campanhas de treinamento, escolha Novo registro, informe título, data, período e responsável, e adicione colaboradores cadastrados. Para phishing, registre envio, clique, reporte e envio de dados; para treinamento, a conclusão. Cada evento admite Sim, Não ou Sem medição. Um clique/reporte exige envio confirmado, e envio de dados exige clique. Colaboradores duplicados no mesmo registro são recusados.

Os percentuais são proporções explícitas: eventos positivos divididos por participantes com aquele evento medido. Eventos de phishing também exigem envio confirmado. Ausência de medição fica fora do denominador; não é convertida em Não. Cada campanha mostra numerador/denominador. A visão geral agrega somas dos eventos e denominadores, sem fazer média simples das porcentagens. Uma pessoa em várias campanhas representa várias observações.

Os nomes e setores são preservados no registro de campanha; transferência posterior não reatribui silenciosamente os eventos antigos. A visão geral permite consultar indicadores por pessoa e setor, usando essas observações. Não apresenta um ranking de valor pessoal ou uma pontuação de risco derivada desses percentuais.

## Metas e regras

Cadastre Regras do programa com data, metas percentuais e critérios/versão. Um registro Concluído torna suas metas disponíveis; o mais recente por data e ID é utilizado na consulta. Treinamento está acima da meta somente com percentual estritamente maior; phishing está abaixo somente com percentual estritamente menor. Igualdade não atinge essas condições. A tela identifica a regra utilizada. Alterar uma regra muda a comparação atual, sem alterar eventos ou o resultado imutável do Assessment de maturidade.

Os percentuais demonstrativos 89%/25% são identificados como exemplos na demonstração; a empresa define suas metas ao cadastrar uma regra real. Regras são editáveis e arquiváveis nesta entrega, com revisão concorrente; um histórico de todas as edições ainda não está implementado.

## Cronograma

A área reúne atividades do planejamento e marcos registrados separadamente. Atividades do planejamento mantêm título, data e responsável e são editadas em Planejamento. Os marcos adicionais têm prazo, responsável, descrição, fim opcional, observações, status e data de conclusão. Concluir exige informar essa data. A aplicação identifica conclusão posterior ao prazo como atraso. A visão geral reúne marcos abertos e atividades de planos planejados em ordem de data.

O status de um marco não conclui automaticamente uma atividade do planejamento; seus registros são independentes. Não há envio de lembretes nesta entrega.

## Comportamentos positivos

Registre pessoa, data, justificativa e evidências. Isso permite consultar fatos positivos preservados, sem inferir recompensa financeira ou alterar automaticamente qualquer score. O colaborador precisa pertencer à empresa.

## Conhecimento e comportamento

A planilha apresenta cinco temas: Responsabilidade e Cultura de Segurança; Proteção da informação e confidencialidade; Controle de acesso e credenciais; Uso aceitável dos recursos; Incidentes e reporte. Eles são mantidos separados dos quatro domínios do questionário de maturidade do programa.

Registre resultados declarados em escala de apresentação 0–5, escolhendo pilar e tema e informando instrumento/versão e evidências. A tela mostra o último resultado declarado por tema/pilar e permite filtro por ano. Isso é registro de resultado existente: não aplica um teste, não cria perguntas oficiais nem simula comportamento. O registro precisa explicar como o instrumento produziu a pontuação. Não há média geral automática entre temas/pilares.

## Risco

Registre uma avaliação declarada por colaborador, com pontuação, classificação Baixo/Médio/Alto/Crítico, critérios/versão e evidências. A visão geral conta classificações da avaliação mais recente por pessoa, excluindo registros arquivados. A classificação é informada pelo avaliador; não é calculada a partir da pontuação.

Não foram automatizados pesos, bônus ou modificadores por tempo de casa da planilha. Para essa etapa, precisamos formalizar instrumentos, população, período, limites inclusivos das faixas, tratamento de ausência de dados e efeito dos modificadores. A aplicação não apresenta um índice calculado de risco humano ou de maturidade geral a partir desses registros. A política local do questionário de maturidade continua independente.

## Operação

Todos os registros são incluídos no backup MariaDB. A migração 0008 adiciona somente program_records, sem modificar respostas ou resultados existentes. Downgrade remove esses registros; não deve ser usado como rotina de atualização. A restauração foi verificada em banco descartável com eventos e snapshots de setor.

Pesquisa por título, filtro de ano, feedback de salvamento e proteção de rascunhos ajudam no uso contínuo. A navegação preserva formulários em andamento; sair e trocar senha ficam bloqueados enquanto há alterações não salvas. PT/EN traduz rótulos, não os dados digitados pela empresa.
