# Operação e recuperação

Os scripts operam somente a instalação Docker selecionada. Por padrão usam a pasta do projeto e `.env`; `-EnvFile` e `-ProjectName` permitem selecionar explicitamente uma instalação de testes.

## Backup

`Backup-SAPO.ps1` executa `mariadb-dump --single-transaction` no MariaDB 11.4, sem criar banco nem alterar contas, copia os bytes com `docker compose cp`, calcula SHA-256 e publica um manifesto versão 2. O dump usa uma visão consistente do banco enquanto a aplicação continua funcionando. Uma cópia incompleta fica com extensão `.partial` e não deve ser restaurada. Não são incluídos volumes de arquivos externos; hoje as evidências são texto no banco.

A pasta de backups, `.env`, `.restore.json`, dumps e arquivos parciais são excluídos do Git e do pacote distribuído. Isso não criptografa os arquivos. Proteja a pasta e mantenha uma cópia fora do computador. Um manifesto pode ser falsificado junto com o dump; origem confiável continua necessária.

## Restauração

O script exige manifesto compatível, SHA-256 correspondente e cabeçalho MariaDB. Cria um banco de nome aleatório `sapo_restore_<guid>`, importa com interrupção no primeiro erro em um banco de staging isolado; DDL no MariaDB não é uma transação única, valida migrations/esquema e presença de administrador quando configurado. Nunca restaura por cima do banco ativo. Migrations desconhecidas são recusadas pelo Alembic.

Sessões restauradas são removidas antes da ativação. O modo `-ValidateOnly` remove o banco temporário após a validação. Erros durante importação/validação também removem somente o banco temporário criado pela operação. O modo de ativação guarda o nome anterior em `.restore.json`, altera `MARIADB_DATABASE` e reinicia os serviços. Falha no reinício tenta reativar o banco anterior; se o Docker estiver indisponível, a configuração anterior fica reposta para a próxima inicialização.

### Voltar ao banco anterior

Abra `.restore.json` e copie `previous_database`. Pare os serviços com `docker compose stop`. No `.env`, substitua somente `MARIADB_DATABASE` por esse nome e rode `docker compose up -d --wait`. As credenciais do banco permanecem as mesmas. Cada restauração guarda apenas o último par de nomes; o banco anterior não é removido automaticamente. Anote os nomes se realizar várias restaurações.

O banco anterior conserva as sessões que existiam nele. Se o retorno ocorrer por suspeita de comprometimento, recupere a senha do administrador após voltar para invalidar essas sessões. Não limpe bancos antigos até conferir os dados restaurados e guardar um backup independente.

## Recuperação administrativa

`python -m app.operations recover-admin` é uma ferramenta de console, sem endpoint público de recuperação. Seleciona um único administrador da empresa instalada, valida comprimento da senha, redefine scrypt com salt novo, zera tentativas/bloqueio e remove todas as sessões em uma transação. Não altera avaliações, evidências ou contas de outras empresas. A nova senha é lida com `getpass`; jamais use parâmetros ou variáveis de ambiente para passá-la.

Na v1, setores/colaboradores, prioridades, políticas locais aprovadas e resultados preservados também são cobertos pelo dump e teste de restauração.

## Referências

Teste reproduzível: `pwsh -File operations/Test-Operations.ps1` (ou `./operations/Test-Operations.ps1` no PowerShell). Cria projeto Compose/volume próprios, dados fictícios e credenciais temporárias; verifica backup, validação sem ativação, promoção, sessão revogada, resposta/evidência/ação/Markdown restaurados, rejeição por checksum e retorno automático após falha simulada de ativação. Remove somente a instalação e a pasta temporária criadas pelo teste. Portas de teste padrão: API 18003, frontend 15176, MariaDB 15433; podem ser alteradas por parâmetros. CI executa esse fluxo em job separado.

[mariadb-dump](https://mariadb.com/docs/server/clients-and-utilities/backup-restore-and-import-clients/mariadb-dump). Não há backup agendado nesta entrega. A rotina deve ser executada antes de atualizações e conforme a frequência de uso da empresa.


Backups antigos PostgreSQL (formato 1) são recusados. O SQL deve ser de origem confiável: checksum não autentica autoria. A conta da aplicação tem privilégios somente no banco selecionado; root é usado dentro do container para criar/remover staging e conceder acesso à conta, sem fornecer root ao backend. O dump cobre tabelas InnoDB em snapshot consistente; não executar DDL/atualizações durante o backup.
