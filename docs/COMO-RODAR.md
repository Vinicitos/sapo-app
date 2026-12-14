# Como rodar o SAPO

## Escopo atual: maturidade primeiro

A categoria Avaliação de maturidade reúne o questionário e as subcategorias Resultados, Plano de ação e Evolução. A biblioteca também está ativa. As demais áreas estão pausadas, com dados preservados. Leia [MATURITY-FIRST.md](MATURITY-FIRST.md) antes de usar os registros das entregas anteriores.


O SAPO atende uma empresa por instalação. Os dados são guardados no MariaDB local. A conta do administrador é criada por você no primeiro acesso.

## 1. Preparar o computador

Instale e abra o Docker Desktop, com containers Linux. Aguarde o Docker ficar ativo. Extraia o pacote do SAPO e abra um terminal na pasta que contém `compose.yaml` e `Start-SAPO.ps1`.

Não é necessário instalar Python, Node ou MariaDB no computador para usar a aplicação com Docker. A primeira inicialização precisa de internet para baixar imagens e dependências.

## 2. Iniciar

Windows, PowerShell:

```powershell
.\Start-SAPO.ps1
```

Se o Windows bloquear o script, use uma exceção apenas nesta janela e execute novamente:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\Start-SAPO.ps1
```

Linux/macOS, Docker Compose e OpenSSL:

```sh
sh start-sapo.sh
```

O instalador cria `.env` com uma senha aleatória do banco. Preserve esse arquivo junto à instalação e mantenha-o privado. Executar o instalador novamente preserva a configuração e os dados existentes.

Abra **http://localhost:5173**. Nesta cópia de desenvolvimento, a instalação Docker usa **http://localhost:5174**; o endereço aparece ao final do instalador.

## 3. Configurar e usar

Informe a empresa, seu nome, e-mail e uma senha de administrador com 12 a 128 caracteres. Depois, entre com esse e-mail e senha. Não existe senha padrão.

Escolha PT ou EN. Clique em **Iniciar avaliação**, responda às perguntas, registre evidências e salve. O botão retoma a avaliação existente. Consulte a biblioteca para ler os materiais do framework.

O envio para revisão exige todas as perguntas respondidas e bloqueia a edição. Em **Diagnóstico e ações**, clique **Revisar critérios de cálculo**, confira as faixas e escalas, escolha a agregação e confirme a aplicabilidade das perguntas. **Aprovar política local** registra sua decisão para a empresa; não publica metodologia oficial. Escolha a política e clique **Concluir e preservar resultado**.

Resultados ficam preservados por ciclo. Em Avaliação, **Iniciar novo ciclo** aparece após a conclusão. O seletor **Ciclo da avaliação** no diagnóstico consulta resultados e ações anteriores. Registre prioridade, responsável e prazo nas ações; para concluir uma ação, inclua evidência.

Em **Pessoas e setores**, cadastre o setor e depois colaboradores. E-mails são únicos na empresa. Você pode editar/transferir/inativar pessoas e renomear setores; excluir setor exige que esteja vazio. Esse cadastro não cria contas de login.

Para dar acesso ao SAPO, clique **Criar usuário** na página inicial ou **Usuários** na barra superior. Preencha nome, e-mail, senha de 12 a 128 caracteres e confirmação. A conta pode entrar imediatamente; sua sessão permanece aberta. Nesta versão todas as contas são administrativas, com acesso às avaliações, ações e criação de outras contas. Cadastre somente administradores autorizados. Não há convite enviado por e-mail. A área lista as contas existentes sem mostrar senhas.

Para trocar sua senha, salve ou descarte os outros formulários e abra **Usuários → Minha senha**. Informe sua senha atual, escolha uma nova de 12 a 128 caracteres e confirme. Depois de salvar, entre novamente: todas as sessões da sua conta são encerradas. Outras contas permanecem conectadas. Se esqueceu a senha atual, siga a recuperação pelo console descrita adiante.

Para importar colaboradores, abra **Pessoas e setores → Importar colaboradores**, escolha um CSV UTF-8, valide a prévia e corrija todos os erros antes de confirmar. Os setores devem existir. Veja [CSV-IMPORT.md](CSV-IMPORT.md).

Em **Planejamento**, defina objetivos, público, temas, responsáveis, período e indicadores. Adicione atividades ao cronograma e salve como rascunho ou planejado; use arquivado para preservar planos antigos. Veja [PLANNING.md](PLANNING.md).

## 4. Parar e voltar

```sh
docker compose stop
docker compose up -d --wait
```

Fechar o navegador não apaga os dados. `docker compose down` preserva o volume. **Não use `docker compose down -v` na instalação da empresa: isso apaga o banco.**

## 5. Fazer backup

No PowerShell, com o SAPO iniciado:

```powershell
.\Backup-SAPO.ps1
```

São criados dois arquivos em `backups`: um `.sql` e seu `.sql.json`. Guarde ambos juntos, em outro local privado. O backup contém empresa, contas, avaliações, respostas e evidências, inclusive hashes de senhas. Ele não é criptografado. O `.env` e o código não são incluídos; preserve a versão do pacote usada e as configurações da instalação separadamente.

Para escolher outra pasta:

```powershell
.\Backup-SAPO.ps1 -Directory 'D:\Backups\SAPO'
```

## 6. Conferir e restaurar

Primeiro, faça uma verificação sem trocar o banco em uso:

```powershell
.\Restore-SAPO.ps1 -BackupFile '.\backups\sapo-SEU-ARQUIVO.sql' -ValidateOnly
```

Para ativar a restauração:

```powershell
.\Restore-SAPO.ps1 -BackupFile '.\backups\sapo-SEU-ARQUIVO.sql'
```

O processo verifica o checksum, restaura em um banco novo, aplica as migrations compatíveis e encerra sessões antigas. Só depois troca a configuração e reinicia o SAPO. O banco anterior permanece guardado. Entre novamente com a senha que existia no momento do backup.

Use apenas backups do SAPO de origem confiável. O checksum detecta alterações no arquivo, mas não comprova quem o criou. A restauração inclui SQL do arquivo. Formato atual: MariaDB 11.4, arquivo SQL de `mariadb-dump` e manifesto versão 2. Backups PostgreSQL anteriores não são aceitos.

Para migrar para outro computador, inicie uma instalação nova sem cadastrar uma empresa, copie o `.sql` e `.json` e execute a restauração. Não altere `MARIADB_PASSWORD` em um volume já inicializado; isso não altera a senha do MariaDB existente.

## 7. Recuperar a senha do administrador

No computador que hospeda o SAPO, com o sistema iniciado:

```powershell
.\Recover-Admin.ps1
```

Digite e confirme a nova senha no console. Ela não aparece na tela e não é passada no comando. A recuperação remove o bloqueio de tentativas e encerra todas as sessões. Volte ao navegador e faça login.

Se houver mais de um administrador:

```powershell
.\Recover-Admin.ps1 -Email 'admin@suaempresa.com'
```

No Linux/macOS, a recuperação também funciona diretamente:

```sh
docker compose exec backend python -m app.operations recover-admin
```

Os scripts de backup/restauração são PowerShell; no Linux/macOS, podem ser executados com PowerShell 7 (`pwsh -File Backup-SAPO.ps1`, por exemplo). A pessoa com acesso ao Docker do computador tem acesso administrativo à instalação.

## 8. Se algo não funcionar

Confira os serviços:

```sh
docker compose ps
docker compose logs --tail 50 backend migrate
```

Se o Docker estiver indisponível, abra o Docker Desktop e aguarde. Se uma porta estiver ocupada, ajuste `SAPO_WEB_PORT`, `SAPO_API_PORT` ou `SAPO_DB_PORT` no `.env` e inicie novamente. Não compartilhe o `.env` nem logs contendo dados privados.

Após atualizar o código, execute o instalador para reconstruir as imagens. Faça backup antes de atualizar e mantenha a versão anterior do pacote.

Detalhes e retorno ao banco anterior: [OPERATIONS.md](OPERATIONS.md).

## Documentação complementar

[Os três pilares do Assessment](ASSESSMENT-PILLARS.md) explica maturidade, conhecimento e comportamento. [Demonstração preenchida](DEMO.md) permite explorar os fluxos com dados fictícios em uma instalação separada.

## Acompanhamento operacional

Barra lateral com visão geral, campanhas, cronograma, resultados por tema, comportamentos positivos, risco declarado e regras locais. Registros manuais persistidos com a migração 0008. Consulte [PROGRAM-RECORDS.md](PROGRAM-RECORDS.md) e [SPREADSHEET-V5-MAPPING.md](SPREADSHEET-V5-MAPPING.md).

## Criação de conta no primeiro acesso

A tela inicial oferece criação de conta; **Já tenho uma conta** abre o login. Novas instalações criam o administrador e a empresa. Em empresas existentes, os cadastros aguardam aprovação em **Usuários**. Consulte [FIRST-ACCESS.md](FIRST-ACCESS.md).
