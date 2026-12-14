# Interação e usabilidade

## Padrão de navegação

As áreas ativas são Avaliação, Resultados, Plano de ação, Evolução, Campanhas e Biblioteca. Os subitens seguem a área atual. No celular, o menu recolhe após a navegação. Áreas pausadas continuam fora do menu.

## Janelas sobre a página

Edições de tarefas, reavaliações, critérios, evidências do questionário, licença e atividades do cronograma abrem em uma janela nativa com fundo desfocado. O foco fica dentro dela e retorna ao controle anterior ao fechar. Escape e o botão de fechar oferecem saída. Edições não salvas exigem confirmação; durante o salvamento a janela não fecha. Campanhas mantêm a página própria, adequada ao preenchimento de participantes e medições.

Evidências do questionário são aplicadas ao rascunho com **Usar evidência**; o botão **Salvar progresso** continua responsável pela persistência. A consulta em uma avaliação encerrada é somente leitura.

## Cartões e lista

Plano de ação, histórico da evolução e campanhas permitem alternar a visualização. A preferência fica neste navegador. Os filtros, dados e operações são os mesmos. Em telas estreitas, a lista se reorganiza verticalmente. Ausência de dados permanece distinta de zero.

## Reavaliação conjunta

1. Concluir as tarefas e registrar evidência da realização.
2. Em Evolução, selecionar uma ou várias questões disponíveis.
3. Informar uma resposta e uma evidência para cada questão.
4. Registrar o conjunto como um ciclo.

O servidor valida o conjunto e grava tudo em uma transação. Uma resposta inválida ou revisão desatualizada impede salvar qualquer item do conjunto. O gráfico recebe um único ponto por ciclo. Eventos antigos continuam separados, sem alteração retroativa. O histórico apresenta o mesmo R para todas as questões do conjunto. Concluir uma tarefa, sozinho, continua sem mudar sua nota.

A migration 0012 adiciona agrupamento opcional aos eventos, preservando linhas anteriores. Downgrade remove o agrupamento dos ciclos novos; aplicar somente em ambiente descartável ou com backup e plano de recuperação.

## Conteúdo das telas

Hashes SHA, caminhos internos, commits e nomes de versões deixam de aparecer como metadados da interface. Permanecem no banco e nas respostas de API para preservar integridade e rastreabilidade. Licença, referências do framework, evidências, validação de campos, cobertura das métricas e avisos sobre alterações não salvas continuam disponíveis. O conteúdo dos documentos não é alterado por essa simplificação.

## Verificação

Testes de API cobrem ciclos com vários itens, rollback, duplicidade, conflito, isolamento e imutabilidade do resultado inicial em MariaDB e SQLite. A revisão de navegador usa somente a instalação fictícia, em português e inglês, incluindo celular, listas, janelas, teclado e um ciclo com duas questões. A revisão é interna, sem pesquisa de usabilidade com participantes externos.

## Correções da auditoria de 4 de dezembro de 2026

- Janelas são suspensas quando sua área fica oculta (inclusive com Voltar), liberando foco e rolagem. Ao retornar à área, a janela reaparece com o rascunho preservado.
- Descartar rascunhos de campanha, cronograma e respostas alteradas exige confirmação. Salvamento em andamento não permite descarte.
- O questionário oferece Revisar e enviar avaliação. Uma janela resume completude por domínio, explica o bloqueio das respostas iniciais e exige confirmação explícita. Fechar a revisão não envia nada. A política continua com aprovação explícita separada; não houve alteração da metodologia.
- Resultados permite escolher Inicial ou Atual após reavaliações, com data correspondente. A situação atual usa as mesmas regras preservadas e o último conjunto de respostas registradas. O resultado inicial não é sobrescrito.
- Participantes permite corrigir nome, e-mail, setor e data de entrada, além de inativar/reativar. Revisão otimista, validação de empresa/setor e conflito de e-mail protegem as alterações. Edições cadastrais não atualizam snapshots de campanhas antigas.
- Campanhas permite pesquisar participantes e filtrar por setor. Adicionar participantes filtrados reúne o grupo à seleção existente, sem remover outras pessoas nem duplicá-las. Novas seleções não oferecem inativos; participantes históricos selecionados continuam consultáveis. O preenchimento em lote continua explicitamente aplicado aos participantes da campanha inteira.
- Esqueci minha senha orienta a recuperação local sem prometer envio de e-mail ou expor credenciais. A recuperação exige acesso ao computador responsável pela instalação.
- Filtros de tarefas, participantes, período das campanhas e domínio do questionário ficam preservados neste navegador, com chaves separadas por organização/avaliação/campanha. Não equivalem a rascunhos persistidos no servidor.

API de participantes: GET /departments e PUT /{id}, dentro da área Awareness já protegida pelo questionário e pela empresa. Reutiliza o serviço de colaboradores. Não exige migration nem reabre outros módulos pausados.

## Listas e identificação de campanhas

A visualização Lista do Plano de ação utiliza uma tabela no mesmo padrão das campanhas, com questão, tarefa, domínio, responsável, prazo, prioridade, status e ações. O título abre os detalhes; editar e reavaliar continuam disponíveis. Cartões e filtros foram preservados. Em telas estreitas, a tabela permite rolagem horizontal dentro da própria área.

Na página individual de phishing ou treinamento, o formulário fica inicialmente recolhido na caixa Informações da campanha. Clique, Enter ou Espaço no cabeçalho abre ou fecha os campos sem desmontar o formulário e sem descartar alterações. O título Editar registro foi retirado. O cronograma mantém seu editor em janela.

Na visão geral, os cartões e a coluna Tipo das listas usam ícone e rótulo juntos: envelope para phishing e capelo para treinamento. Texto e ícones distinguem tipos mesmo sem percepção de cores. O texto acompanha o idioma da interface.

## Detalhes em janelas

Dados de gráficos de campanhas, valores de evolução, detalhes das respostas, informações de campanhas e consultas complementares dos registros legados usam `Popup` com o `Modal` existente. O diálogo bloqueia interação com o fundo e aplica desfoque, permite fechamento por botão ou Escape e limita a rolagem ao conteúdo. A edição de campanha mantém o rascunho ao fechar a janela; salvar e descartar continuam ações explícitas. Categorias da biblioteca e menus de navegação mantêm sua expansão hierárquica.

A visão de risco possui ordenação por botões nos cabeçalhos, indicação `aria-sort`, faixas com texto e cor e estado Sem medição distinto de Baixo. A ordenação deixa valores desconhecidos ao final em ambas as direções.
