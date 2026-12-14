# Produto

## Escopo atual: maturidade primeiro

A categoria Avaliação de maturidade reúne o questionário e as subcategorias Resultados, Plano de ação e Evolução. A biblioteca também está ativa. As demais áreas estão pausadas, com dados preservados. Leia [MATURITY-FIRST.md](MATURITY-FIRST.md) antes de usar os registros das entregas anteriores.

SAPO (Security Awareness Program Open-source) é a aplicação local do framework de conscientização: Assessment → Planejamento → Execução → Avaliação → Evolução → novo Assessment. A empresa executa o sistema e conserva seus dados localmente. Ver docs/FRAMEWORK.md para o entendimento do repositório principal e as decisões desta conversa.

O percurso principal é a autoavaliação de uma empresa por instalação, com seu time, setores e histórico. Os modelos de organização ficam preservados; hospedagem SaaS e gestão de múltiplos clientes estão fora do produto atual. O início da avaliação é um único botão que cria ou retoma o registro da empresa.

## MVP
Organizations: empresas, identificação e histórico.
Users/Departments: identidade, memberships por organização, papéis e setores; colaboradores são registros distintos de contas de login, com vínculo a setor e inativação.
Maturity: frameworks versionados, domínios, controles/perguntas, opções, respostas, evidências, resultados e planos de ação.
Framework Library: leitura local dos Markdown do repositório principal, com idioma, busca por título/categoria, origem e versão. Não depende de acesso ao GitHub em tempo de execução.
People: importação de novos colaboradores por CSV, com prévia e validação integral antes de salvar; setores existentes, sem criar contas de login.
Awareness: planejamento entregue com objetivos, público, temas, período, responsável, indicadores/metas e cronograma de atividades. Vínculo opcional a uma avaliação da empresa; rascunho, planejado e arquivado; edição concorrente protegida. Ver PLANNING.md e CSV-IMPORT.md.
Administradores implementados com setup, login/logout, criação de contas pela página inicial/área Usuários e membership restrita à empresa da instalação. Todas as contas atuais são administrativas; avaliador e leitor são fases futuras. Cadastro exige nome, e-mail único e senha com confirmação na interface. Não envia convites. Toda interface tem versões PT/EN, incluindo questionário e acesso. Mensagens técnicas de instalação ficam na documentação, sem banners na experiência principal.

Minha senha permite troca da própria senha mediante confirmação da atual; encerra somente sessões da própria conta. Recuperação sem senha atual depende do console local. Trocar senha não pode descartar formulários pendentes.

Operação implementada: backup/restauração com verificação e banco anterior preservado, recuperação de senha pelo console local e guia de execução. Diagnóstico das respostas salvas e plano de ação básico com responsável/prazo/status/evidência estão disponíveis. Cada ação preserva a resposta e o material Markdown escolhido pela empresa; materiais atuais são orientações gerais. Prioridade e histórico por ciclo estão disponíveis; auditoria completa de edições e vínculos oficiais por controle são evoluções posteriores.

## Critérios de conclusão do MVP
Usuário autenticado acessa somente organizações autorizadas; cria avaliação no catálogo de referência e aprova uma política local revisada, responde com evidências, conclui com validação de completude e vê resultado geral/por domínio reproduzível. Novo framework não altera avaliações encerradas. Plano de ação tem responsável, prioridade, prazo e status. Testes cobrem tentativa de acesso entre organizações.

## Posterior
O Assessment completo tem maturidade, conhecimento e comportamento; o formulário atual implementa apenas a frente de maturidade. As três frentes e sua consolidação precisam de metodologia documentada.
Awareness: execução/participação, campanhas e treinamentos; planejamento e cronograma já disponíveis.
Human Risk: indicadores por colaborador/setor, com metodologia própria; pontuação não equivale automaticamente a risco.
GoPhish: serviço externo para execução e resultados das campanhas, por API.
LMS: serviço externo (Moodle como candidato) para cursos e conclusões.
Resultados comportamentais serão evidências complementares, sem modificar arbitrariamente a maturidade declarada.

## Documentação complementar

[Os três pilares do Assessment](ASSESSMENT-PILLARS.md) explica maturidade, conhecimento e comportamento. [Demonstração preenchida](DEMO.md) permite explorar os fluxos com dados fictícios em uma instalação separada.

## Acompanhamento operacional

Barra lateral com visão geral, campanhas, cronograma, resultados por tema, comportamentos positivos, risco declarado e regras locais. Registros manuais persistidos com a migração 0008. Consulte [PROGRAM-RECORDS.md](PROGRAM-RECORDS.md) e [SPREADSHEET-V5-MAPPING.md](SPREADSHEET-V5-MAPPING.md).


## Ampliação ativa: campanhas de conscientização

Importação do público após maturidade completa; Visão geral, Risco operacional, Cronograma anual, Phishing e Treinamento. Registros manuais em `program_records.data`, eventos nullable e tarefas/subtarefas validadas, sem nova migration. Regras, denominadores e acesso: [CAMPAIGN-DASHBOARDS.md](CAMPAIGN-DASHBOARDS.md). Integrações externas e demais módulos continuam planejados/pausados.
