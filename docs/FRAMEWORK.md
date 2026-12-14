# Framework SAPO e aplicação local

## Biblioteca atual — v7

42 documentos (21 por idioma). A edição `program-guides-v1` acrescenta planejamento anual, phishing, treinamentos, indicadores/cobertura, interpretação de risco e revisão do programa. Consulte [DOCUMENTATION.md](DOCUMENTATION.md). Os 30 documentos anteriores, seus hashes e o snapshot oficial permanecem intactos. Os novos textos são sugestões de apoio da aplicação; não alteram metodologia oficial, dados ou funcionalidades. O README e as orientações bilíngues de contribuição do repositório principal foram novamente consultados em 26/11/2026, sem publicação remota nesta entrega.

## Fonte examinada
Repositório principal: https://github.com/Vinicitos/sapo_security_awareness
Snapshot lido: `16eba6c21e3af87ead9e9ba8c20c3b0d4a46c543`, obtido em 6 de outubro de 2026.
Foram lidos os README e guias de contribuição em português/inglês, Como começar/Getting started, Ciclo de vida e estrutura/Lifecycle and Structure, a licença e o diagrama em PNG.

SAPO significa **Security Awareness Program Open-source**. O framework organiza programas de conscientização em Segurança da Informação; a aplicação oferece meios de aplicar e registrar esse programa na própria empresa. Não é um modelo genérico de maturidade de todos os processos de Segurança da Informação.

## Entendimento dos documentos
O ciclo conceitual tem cinco componentes: Assessment, Planejamento, Execução, Avaliação e Evolução. A avaliação alimenta ajustes e um novo diagnóstico, aproveitando os registros de ciclos anteriores.

O guia Como começar apresenta uma sequência operacional em sete passos: Assessment, Planejamento, Alinhamento, Configurações iniciais, Linha-base, Programa e Novo ciclo. Alinhamento e preparação devem aparecer como atividades de planejamento/execução na aplicação, sem criar uma segunda metodologia concorrente. O posicionamento da linha-base nesses dois níveis de descrição precisa ser detalhado no documento de Assessment antes de estabelecer transições obrigatórias.

O Assessment compreende três frentes:
- Maturidade: estrutura, processos e práticas do time responsável pelo programa.
- Conhecimento: avaliação dos colaboradores para identificar lacunas.
- Comportamento: três simulações de phishing com abordagens diferentes; este requisito está nos documentos, mas execução, critérios e consolidação ainda não estão detalhados.

O formulário baseado na planilha cobre apenas maturidade. Conhecimento e comportamento serão módulos/indicadores próprios. A mera contagem de respostas não determina maturidade, e eventos comportamentais não devem mudar arbitrariamente seu score.

O planejamento precisa relacionar diagnóstico a objetivos, público, temas, ações, materiais, cronograma, responsáveis, recursos e indicadores. A execução registra as ações e participação. A avaliação examina efetividade, conhecimento, comportamento e feedback além de conclusão de treinamentos. A evolução registra aprendizados e mudanças para o próximo ciclo.

Princípios: continuidade, adaptabilidade, base em evidências, foco no comportamento, melhoria contínua e mensuração. As recomendações são adaptáveis ao contexto da empresa; não devem virar exigências inflexíveis sem decisão metodológica explícita.

## O que existe e o que falta na fonte
Há oito Markdown (quatro por idioma) e um diagrama. A licença é MIT e foi preservada junto à cópia do conteúdo.
O repositório ainda não apresenta o questionário detalhado do Assessment, regras oficiais de cálculo, faixas de maturidade ou um catálogo individual de procedimentos de ação. O documento de ciclo informa que métodos/questionários/métricas serão detalhados em documento específico. Não inventar esses documentos nem apresentar a planilha de referência como metodologia oficial já aprovada.

## Decisões de produto desta conversa
- Distribuição autohospedada: a empresa executa SAPO e MariaDB no próprio computador/servidor e mantém os dados sob seu controle.
- Uma organização por instalação é o percurso principal. Os modelos existentes de organização serão mantidos; atender múltiplos clientes não é prioridade nem requisito para lançar o produto local.
- Sem dependência de SaaS, telemetria ou sincronização automática com GitHub para avaliar ou ler os materiais.
- Bibliotecas e imagens Docker podem exigir Internet na instalação inicial; depois de instalar os componentes, a leitura dos documentos locais não exige conexão externa.
- Acesso pela rede interna requer autenticação/permissões e configuração adequada antes de uso real. A instalação local tem acesso administrativo autenticado; papéis adicionais e operação em rede são etapas posteriores.

## Biblioteca entregue
Área Biblioteca do framework, com idioma global PT/EN, filtro por título/categoria, conteúdo Markdown formatado, tabelas, diagrama local e links internos entre traduções/guias. Exibe caminho de origem, commit e link opcional para o original. A versão é um snapshot, não uma cópia automaticamente atualizada.
Markdown é conteúdo de leitura: HTML embutido é omitido, código não é executado e imagens remotas não são carregadas. A API só expõe documentos e assets enumerados no snapshot; não aceita caminhos arbitrários do computador.

Snapshot: backend/app/modules/framework_library/content/. O manifest descreve os oito documentos e SHA-256; LICENSE preserva os termos do conteúdo. Nenhuma migration nova é necessária para uma biblioteca somente de leitura. A licença do conteúdo não define automaticamente a licença do código novo da aplicação, que ainda não foi escolhida.

## Ligação futura entre diagnóstico e ação
Cada procedimento futuro deverá ter identificador estável, etapa do ciclo, objetivo, público, pré-requisitos, passos, responsáveis sugeridos, evidências esperadas, indicadores e versão de origem. Pode ser um índice separado, preservando os Markdown padrão do repositório; não exigir frontmatter em documentos que hoje não o possuem.
Os vínculos pergunta/controle → orientação → ação deverão ser explícitos e revisados. Plano de ação da empresa guardará responsável, prazo, status, evidências e a versão do documento utilizado. Atualizar uma orientação não reescreve o histórico de ações ou avaliações anteriores.

## Próximas entregas prioritárias
1. Configuração inicial e acesso administrativo entregues; próximos: recuperação de acesso, backup e contas do time.
2. Documento oficial de metodologia: escalas, denominadores, faixas, regras de agregação, N/A e exemplos aprovados.
3. Procedimentos de ação publicados no repositório, vínculos ao diagnóstico e plano de ação dentro da aplicação.
4. Ciclos do programa, cronograma, conhecimento e linha-base comportamental.
5. GoPhish/LMS como integrações opcionais do ambiente da empresa.

Não houve push, criação de issue ou alteração no repositório principal. As mudanças estão apenas na cópia local do projeto da aplicação.

## Biblioteca v2 — guias de maturidade

Os quatro textos existentes de cada idioma estão agrupados em **Comece aqui / Start here**, com conteúdo, SHA-256, licença e commit originais intactos. **Avaliação de maturidade / Maturity assessment** acrescenta seis guias por idioma: preparação, domínios, respostas/evidências, resultados, ações e evolução. Total: vinte documentos, dez em cada idioma.

Os guias novos são documentação explicativa da aplicação, versão `maturity-guides-v1`, e não publicam critérios oficiais. Têm origem `application`, caminho lógico próprio, hash individual e nenhuma URL/commit fictício do GitHub. A revisão do índice é `library-v2`; o commit do snapshot continua pertencendo aos oito textos importados. Os novos links entre guias resolvem localmente. A mudança não altera snapshots de ações, questionários, políticas ou resultados anteriores.

## Biblioteca v3 — categorias expansíveis e apresentação à gestão

O índice enumera cinco categorias PT-BR/EN em ordem: Comece aqui, Avaliação de maturidade, Políticas, Campanhas e Indicadores. As três últimas estão vazias. Cada título é um botão com estado expandido e vínculo ao conteúdo; clique abre/fecha sem interromper a leitura. A categoria do documento selecionado se abre ao navegar, inclusive por link direto. Busca revela as categorias correspondentes e a troca de idioma mantém o guia equivalente.

O último guia da avaliação é **Apresentar o diagnóstico à gestão / Present the assessment to management**, versão `maturity-guides-v1`: roteiro, interpretação dos gráficos, prioridades, recursos, decisões e acompanhamento, com exemplo fictício. Não gera slides/relatórios, nem cria regras de maturidade ou promessas de redução de risco. Total: 22 documentos, onze por idioma. Os vinte documentos anteriores e seus hashes permanecem intactos.

## Biblioteca v6 — política e fluxo de campanhas

Adicionados seis documentos (PT-BR/EN), versão policy-campaign-guides-v1: Política de Conscientização e Anexo A — Orientação, recorrência e medidas disciplinares em Políticas; Criar e acompanhar uma campanha: fluxo prático em Campanhas. Dois fluxogramas PNG locais acompanham o guia, com texto alternativo e sequência também descrita no Markdown. Total: 30 documentos. Snapshot oficial preservado; os novos textos são propostas para o framework criadas na aplicação, sujeitas à aprovação da empresa. Anexo distingue orientação, impedimentos e descumprimento confirmado, sem punições por pontuação ou aplicação automática. Referências complementares oficiais NIST e CLT foram consultadas; não há regra disciplinar oficial inventada nem novo fluxo operacional de sanções.
