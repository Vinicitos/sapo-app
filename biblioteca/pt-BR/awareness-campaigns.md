# Campanhas de conscientização em Segurança da Informação

Uma campanha é uma atividade com objetivo, público, tema, período, responsável e acompanhamento. No SAPO, ela transforma o diagnóstico de maturidade em ações do programa: preparar pessoas para reconhecer situações suspeitas e praticar a resposta esperada.

Este guia descreve o uso da aplicação e uma proposta de organização do trabalho. Não publica novos critérios oficiais do framework. Um programa contínuo pode combinar conscientização, treinamento e avaliação, adaptados ao público, e usar métricas para melhorar suas ações; essa abordagem também aparece no [NIST SP 800-50 Rev. 1](https://csrc.nist.gov/pubs/sp/800/50/r1/final).

## Maturidade, campanhas e aprendizado

A avaliação de maturidade verifica a estrutura e as práticas do programa. Uma campanha registra uma atividade realizada com os colaboradores. Concluir um treinamento ou melhorar a taxa de reporte não altera automaticamente a nota de maturidade: uma questão só evolui quando a prática correspondente é reavaliada com evidência.

Treinamento tem como foco apresentar e exercitar um tema. Uma simulação de phishing oferece um cenário controlado para observar reconhecimento e reporte. O objetivo do acompanhamento é identificar necessidades de orientação e aperfeiçoar o programa. Conclusão indica participação; não demonstra, sozinha, conhecimento adquirido. Clique e reporte são eventos observados; não definem isoladamente o comportamento de uma pessoa.

## Prepare o público

1. Responda e salve o questionário completo de maturidade.
2. Abra **Campanhas de conscientização** e baixe o modelo da planilha.
3. Preencha nome, e-mail, data de entrada na empresa e setor. Salve como CSV UTF-8.
4. Importe, revise a prévia e confirme somente quando todas as linhas estiverem válidas.
5. A confirmação abre a Visão geral. Use **Gerenciar participantes** para adicionar outras pessoas.

O cadastro de colaboradores não cria contas de acesso. Setores novos são criados apenas na confirmação. Pessoas já cadastradas não são sobrescritas pela importação.

## Planeje uma campanha

Defina um objetivo observável, como praticar o reporte de mensagens suspeitas. Escolha o público e um tema adequado ao contexto; registre o responsável e as datas. Determine qual comportamento será observado e como seus resultados serão registrados. Metas devem ser decisões da empresa, não valores apresentados como oficiais pelo SAPO.

No **Cronograma**, escolha o ano e crie uma atividade. Divida o trabalho em tarefas e subtarefas, com responsáveis, prazos e status. Exemplo:

- Campanha de phishing de dezembro.
  - Definir o tema e o público.
  - Preparar o modelo.
    - Revisar a linguagem e o cenário.
    - Validar o material com o responsável.
  - Organizar a execução autorizada.
  - Conferir as medições e preparar a orientação posterior.
  - Registrar aprendizados e próximos ajustes.

A atividade do cronograma e o registro da campanha são separados. Salvar o cronograma não cria nem executa uma campanha automaticamente.

## Registre phishing e treinamento

Em **Campanhas de phishing** ou **Campanhas de treinamento**, selecione **Registrar campanha**. Informe título, tema, datas, responsável, status, evidência e participantes. Clique no título ou em **Abrir campanha** para acessar a página dedicada e atualizar resultados; se outro administrador salvar uma versão antes de você, o SAPO rejeita a edição desatualizada.

Para phishing, registre envio, abertura, clique, reporte e, quando aplicável, envio de dados. Para treinamento, registre se cada participante concluiu. Cada resultado admite **Sim**, **Não** e **Sem medição**. Não preencha Não para representar um dado que você ainda não tem. Abertura, clique e reporte positivos exigem envio confirmado; envio de dados exige clique. Um clique não comprova que houve abertura rastreada.

Nesta entrega, as medições são manuais. A aplicação não dispara e-mails, hospeda aulas ou sincroniza resultados de GoPhish/LMS. Planejar, registrar execução e registrar medição são etapas distintas.

## Preencha resultados em lote

Cada campanha possui sua própria página. Selecione o público e use **Selecionar todos** quando a campanha incluir todos os colaboradores cadastrados. Em **Preenchimento em lote**, escolha o resultado, o valor Sim/Não/Sem medição e o alcance: todos os participantes da campanha ou somente resultados ainda sem medição. Clique **Aplicar aos participantes** e ajuste as exceções na tabela.

Os atalhos **Marcar envio para todos** e **Marcar todos como concluídos** atuam sobre todos os participantes selecionados. Nenhum atalho adiciona pessoas automaticamente. **Desfazer último preenchimento em lote** restaura os resultados anteriores à última aplicação; ajustes manuais na tabela encerram essa opção para preservar as novas exceções. A aplicação rejeita lotes inconsistentes integralmente, sem corrigir outros eventos silenciosamente.

Essas alterações são um rascunho até clicar **Salvar**. Ao salvar uma campanha nova, a URL passa a conter seu identificador e pode ser reaberta diretamente. Navegar para outras páginas preserva o formulário; use **Continuar campanha aberta** para retomá-lo. Descartar alterações abandona o rascunho, sem apagar a campanha salva.

## Leia os painéis

| Página | O que consultar |
| --- | --- |
| Visão geral | Campanhas cadastradas e distribuição por tipo. |
| Risco | Índice operacional individual e da empresa, fórmula e cobertura. |
| Cronograma | Atividades por ano, tarefas, subtarefas e andamento. |
| Campanhas de phishing | Envios, aberturas, cliques, reportes, taxas e rankings de pessoas/setores. |
| Campanhas de treinamento | Inscrições, conclusões, taxa de conclusão e rankings. |

Somente campanhas em andamento ou concluídas entram nas medições; planejadas, bloqueadas e arquivadas ficam fora. As taxas usam resultados conhecidos. Uma pessoa em três campanhas contribui com três observações. Compare a cobertura, o público e os cenários antes de interpretar variações: uma amostra pequena ou temas diferentes limita a comparação.

As linhas apresentam uma taxa por campanha, em ordem de data. Lacunas sem medição interrompem a linha. A tabela do gráfico permite conferir datas, taxas e observações. Os rankings são relativos aos registros disponíveis e não estabelecem faixas oficiais de classificação.

## Entenda o risco operacional

O índice local `sapo-operational-risk-v1` varia de 0 a 100; menor é melhor:

`risco individual = (% de cliques + (100 − % de reportes) + (100 − % de conclusão)) / 3`

Só recebe pontuação quem tem as três dimensões medidas. O índice da empresa é a média dessas pontuações individuais, com a cobertura indicada. Sem medição não significa risco baixo. A fórmula é uma regra local da aplicação, separada da maturidade e de algoritmos de fornecedores.

## Feche o ciclo

Conferir resultados é o início da avaliação. Registre o que funcionou, as dificuldades encontradas, a orientação oferecida e o que será ajustado. Use evidências e feedback para planejar a próxima atividade. Apresente à gestão o objetivo, o público, a cobertura e os resultados, distinguindo participação, conhecimento e comportamento.

## Exemplos da demonstração

A instalação separada possui campanhas com resultados aleatórios fictícios: **Mensagem do Teams**, **Acesso na Rússia**, **Credenciais de acesso**, **QR Codes** e **Escaneie esse QR Code**. Os exemplos servem para explorar os gráficos; não representam pessoas reais nem evidências de execução.

Continue com [Acompanhar a evolução](assessment-evolution.md).
