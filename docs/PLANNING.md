# Planejamento do programa

**Escopo atual:** avaliação de maturidade, resultados e biblioteca. As capacidades adicionais descritas neste documento estão pausadas. Consulte [MATURITY-FIRST.md](MATURITY-FIRST.md).


Primeira entrega de Awareness, solicitada para aplicar a etapa de planejamento do framework. A empresa define objetivos, público, temas, responsável, período e indicadores/metas; pode vincular uma avaliação de maturidade da própria empresa. Indicadores são definições textuais, sem pontuação ou medição automática.

Em **Planejamento**, preencha **Novo planejamento**. Um rascunho pode ser salvo sem atividades. Para marcar **Planejado**, inclua pelo menos uma atividade no cronograma. Cada atividade tem nome, tema, data, responsável, indicador e meta. Datas devem estar dentro do período do programa, cujo fim não pode preceder o início. Máximo: 100 atividades por plano.

Planos salvos aparecem na lista e podem ser editados. Arquivado preserva o plano para consulta. Não há exclusão. Revisões impedem que uma edição antiga sobrescreva outra: diante de conflito, descarte o rascunho e carregue novamente o plano. Rascunhos permanecem ao navegar entre áreas; salve ou descarte antes de sair/trocar sua senha. Interface PT/EN; textos digitados permanecem no idioma original.

API: GET/POST `/organizations/{organization_id}/program-plans`, PUT no `/{plan_id}`. Sessão administrativa, empresa autorizada e cabeçalho de escrita obrigatórios. Módulo `app.modules.awareness`, tabela `program_plans`, migration 0007. Cronograma em JSON validado; atualização de todo o plano é atômica e usa revisão concorrente. Backup inclui plano e atividades. Downgrade remove a tabela; apenas para testes descartáveis.

Esta entrega organiza o planejamento. Execução/participação, envio de campanhas, treinamentos, coleta de indicadores, GoPhish e LMS continuam futuros. O vínculo com avaliação é uma referência e não altera suas respostas, política ou resultado. Não substitui os planos de ação por pergunta já existentes em Diagnóstico e ações.
