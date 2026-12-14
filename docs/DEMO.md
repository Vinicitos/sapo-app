# Demonstração com conta e questionário preenchido

**Escopo atual:** avaliação de maturidade, resultados, biblioteca e os cinco painéis de campanhas. Demais capacidades operacionais estão pausadas. Consulte [MATURITY-FIRST.md](MATURITY-FIRST.md).


A demonstração roda separadamente da instalação da empresa, com projeto Docker `sapo-demo`, volume próprio e banco `sapo_demo`. Nenhum dado real é copiado. Use-a para explorar telas e fluxos antes de preencher sua avaliação.

## Iniciar no Windows

Com Docker Desktop iniciado, execute na pasta do SAPO:

```powershell
.\Start-Demo.ps1
```

Abra **http://localhost:5175**. Entre com **demo@example.test** e a senha gerada no arquivo privado `backups/demo/ACESSO.txt`. Não existe senha fixa distribuída no código. A instalação principal continua usando suas próprias portas e dados.

As portas da demonstração são: aplicação 5175, API 8002 e MariaDB 15435, todas restritas ao computador local. O arquivo `backups/demo/.env` preserva as configurações e credenciais; não o publique ou compartilhe. O diretório `backups/` é excluído do pacote distribuído.

## O que está preenchido

- Empresa Horizonte e administrador, identificados como demonstração fictícia.
- As 73 perguntas respondidas com valores variados, evidências fictícias e observações nos quatro domínios.
- Avaliação enviada para revisão, disponível em Avaliação e Diagnóstico e ações.
- Três ações com responsáveis, prazos, prioridades e material do framework preservado.
- Três setores e três colaboradores fictícios, sem contas de login próprias.
- Um programa planejado com objetivos, público, temas, indicador/meta e atividade no cronograma.

Não há política local aprovada nem resultado de maturidade fabricado. Você pode revisar e aprovar critérios nessa demonstração para explorar a conclusão. Isso não aprova a metodologia da empresa real ou do framework. Todos os registros são exemplos; não comprovam controles nem medições.

Executar o iniciador novamente preserva senhas, edições e ciclos criados na demonstração. O seed cria os registros numa única transação somente quando a instalação está vazia. Recusa uma instalação existente sem a identificação de demonstração. O comando do seed exige `SAPO_DEMO=true` e banco dedicado `sapo_demo`; não é executado pelo início normal da aplicação.

## Pausar e retomar

Na pasta do projeto:

```powershell
docker compose --env-file backups/demo/.env --project-name sapo-demo -f compose.yaml -f compose.demo.yaml stop
```

Para retomar, execute `Start-Demo.ps1` novamente. O volume permanece preservado. Se trocar a senha pela interface, use a nova senha; o arquivo ACESSO.txt registra somente a senha inicial. Para recuperação, utilize `Recover-Admin.ps1 -EnvFile backups/demo/.env -ProjectName sapo-demo -Email demo@example.test`, conforme [OPERATIONS.md](OPERATIONS.md).

Não use as credenciais de demonstração na instalação da empresa. O seed não é um mecanismo de importação de dados reais.

## Acompanhamento operacional

Barra lateral com visão geral, campanhas, cronograma, resultados por tema, comportamentos positivos, risco declarado e regras locais. Registros manuais persistidos com a migração 0008. Consulte [PROGRAM-RECORDS.md](PROGRAM-RECORDS.md) e [SPREADSHEET-V5-MAPPING.md](SPREADSHEET-V5-MAPPING.md).


## Cinco campanhas com resultados aleatórios

Os exemplos `demo-campaigns-v1` são adicionados apenas à demonstração: Mensagem do Teams, Acesso na Rússia, Credenciais de acesso, QR Codes e Escaneie esse QR Code. Usam os colaboradores fictícios, datas anteriores à criação e status concluído, com evidência de que nenhum envio/treinamento real ocorreu. Resultados pseudorrandômicos usam sementes fixas por exemplo; percentuais não são metas nem tendências garantidas.

A ampliação é transacional e idempotente: reiniciar adiciona somente exemplos ausentes, identificados pelo campo de metodologia. Títulos, resultados, arquivamentos e demais edições existentes são preservados; credenciais e avaliação não mudam. O seed da instalação principal não é executado. Não apague o marcador da metodologia via API se quiser preservar essa identificação.

Guia na biblioteca: categoria Campanhas, em PT/EN. Cópias locais: [AWARENESS-CAMPAIGNS.md](AWARENESS-CAMPAIGNS.md) e [AWARENESS-CAMPAIGNS-EN.md](AWARENESS-CAMPAIGNS-EN.md).

## Identidades simuladas

A conta administrativa usa o nome Mariana Souza. Os participantes gerados são Ana Paula Martins, Bruno Henrique Costa e Camila Rodrigues Alves. São nomes inventados para uma simulação plausível, sem dados de pessoas reais. E-mails continuam no domínio reservado `example.test` e a empresa mantém a identificação de demonstração.

`update_demo_names` atualiza somente os nomes genéricos originais da instalação dedicada, incluindo os nomes correspondentes nos registros demonstrativos de participação. Não altera resultados, respostas, credenciais ou nomes editados pelo usuário. Executar novamente não reaplica a alteração. O CLI da demo exige o banco `sapo_demo`, a flag explícita e a identificação de demonstração.
