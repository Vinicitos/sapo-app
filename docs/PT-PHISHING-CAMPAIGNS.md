# Conduzir uma campanha de phishing educativo

**Guia de apoio SAPO — sugestão adaptável, versão program-guides-v1.** O propósito é observar e desenvolver reconhecimento e reporte em um exercício autorizado. Este roteiro não cria critérios oficiais de maturidade nem uma política disciplinar.

## Preparação e responsabilidades

Tenha um objetivo, público atualizado, canal de reporte, janela de execução e autorização. O responsável pelo programa coordena; Segurança revisa o cenário; TI verifica entrega, eventos técnicos e atendimento a reportes. Combine quem pode interromper o exercício se surgirem efeitos inesperados ou um incidente real.

Escolha um cenário relacionado ao cotidiano do público. Registre sinais disponíveis, contexto e dificuldade esperada. O [NIST Phish Scale](https://csrc.nist.gov/pubs/tn/2276/final) descreve uma forma de analisar dificuldade de detecção; o SAPO não calcula essa escala automaticamente.

## Roteiro de execução

1. Escreva um briefing: objetivo, tema, público, responsável, datas, dados necessários, eventos observados e plano de feedback.
2. Prepare material seguro. Não colete senhas reais, execute malware ou explore sistemas. Evite temas que provoquem sofrimento desnecessário.
3. Revise texto, links e páginas de destino com os responsáveis. Teste em um grupo autorizado, conferindo filtros de e-mail, scanners, pré-visualizações e o canal de reporte.
4. Registre a autorização e execute com os meios aprovados pela empresa. Cadastrar uma campanha no SAPO não dispara mensagens.
5. Abra a página própria da campanha, selecione participantes e registre dados verificados. Indique a origem das medições na evidência.
6. Confira eventos indevidos e exceções antes de salvar. Use preenchimento em lote somente para resultados efetivamente confirmados em todas as pessoas selecionadas.
7. Ofereça feedback reservado e registre as melhorias para o próximo exercício.

## Como registrar os eventos

| Evento | Cuidado na interpretação |
|---|---|
| Enviado | Confirme o registro de envio; não o confunda com leitura. |
| Aberto | Pixel e pré-visualização podem gerar registros técnicos; ausência de abertura medida não impede clique. |
| Clicado | Valide se o evento corresponde a uma interação da pessoa, não a scanner. |
| Reportado | Use a fonte do canal de reporte e preserve também o clique, se ambos ocorreram. |
| Dados enviados | Observe apenas a ação simulada necessária, sem armazenar credenciais reais. |

Na aplicação, abertura, clique e reporte positivos exigem envio confirmado; envio de dados positivo exige clique. Resultado desconhecido fica Sem medição. Não preencha Não apenas porque um evento não apareceu em uma fonte incompleta.

## Exemplo e encerramento

Um exercício sobre acesso suspeito pode avaliar se o participante verifica o aviso por um canal conhecido e reporta a mensagem. Registre cenário, sinais, público, origem dos eventos, dificuldades e feedback. Um clique isolado não demonstra negligência; uma campanha sem cliques não comprova proteção contra outros ataques.

Antes de encerrar, confirme medições e cobertura, público correto, feedback oferecido e ações com responsável. Compare campanhas apenas com contexto, dificuldade e qualidade dos dados explícitos. Situações reais seguem resposta a incidentes imediatamente, sem esperar o encerramento do exercício.

Leia [indicadores](PT-CAMPAIGN-INDICATORS.md), [interpretação do risco](PT-RISK-INTERPRETATION.md) e [Anexo A](PT-AWARENESS-ACCOUNTABILITY.md). GoPhish permanece uma integração futura; este roteiro não depende de fornecedor.
