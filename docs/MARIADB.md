# Infraestrutura MariaDB

O SAPO usa MariaDB 11.4, SQLAlchemy 2, PyMySQL e Alembic. Esta entrega começa com um banco novo; não transfere registros do antigo PostgreSQL. O frontend, questionário e biblioteca permanecem os mesmos.

## Instalação

Execute `Start-SAPO.ps1` ou `sh start-sapo.sh` com Docker ativo. O instalador cria `.env` com MARIADB_USER, MARIADB_PASSWORD, MARIADB_DATABASE e MARIADB_ROOT_PASSWORD. Senhas geradas são aleatórias; root é separado da conta da aplicação. Nunca publique esse arquivo.

O serviço `db` usa a imagem `mariadb:11.4`, volume `mariadb_data`, InnoDB, charset utf8mb4, collation utf8mb4_bin e horário UTC. A collation preserva distinções de texto; normalização de e-mail permanece responsabilidade da aplicação. Escritas concorrentes usam revisões e bloqueios de linhas; o servidor usa READ COMMITTED. Porta padrão do banco 3306, restrita a 127.0.0.1. Backend e frontend continuam nas portas configuradas por SAPO_API_PORT e SAPO_WEB_PORT.

Na instalação desta máquina: site http://localhost:5174 e API 8001. Ao abrir o banco novo, configure a empresa e crie a conta administrativa; contas do PostgreSQL não foram importadas.

## Banco novo e revisões

A cadeia explícita 0001–0011 foi adaptada para criação limpa no MariaDB. O documento congelado da ação usa LONGTEXT, o id fixo da instalação não usa AUTO_INCREMENT e downgrades removem tabelas com seus índices de FK juntos. Essas adaptações são para novas instalações; não constituem um caminho de conversão de volume PostgreSQL.

JSON usa o tipo do dialeto MariaDB, com validação de documento JSON. Datas com horário são normalizadas para UTC na escrita e retornam com fuso UTC na API. A instalação aplica migrations antes de iniciar o backend; não cria tabelas no startup.

Volumes antigos PostgreSQL não são usados nem montados no MariaDB. A troca do nome de volume evita reinterpretar arquivos de outro motor. Não há necessidade de removê-los para executar esta versão.

## Backup e recuperação

Leia [OPERATIONS.md](OPERATIONS.md) e [COMO-RODAR.md](COMO-RODAR.md). Backups novos são `.sql` + `.sql.json`, manifesto 2 com motor e série MariaDB, gerados por mariadb-dump. Formato PostgreSQL anterior não é restaurável por estes scripts.

Restauração cria staging, importa, verifica migrations e administrador e invalida sessões restauradas antes de ativar. O banco anterior fica preservado. DDL MariaDB não permite tratar a importação inteira como uma única transação; isolamento do staging impede que falhas alterem o banco ativo.

## Desenvolvimento e testes

Conexão: `mariadb+pymysql://USUARIO:SENHA@localhost:3306/sapo?charset=utf8mb4`. Para desenvolvimento com caracteres reservados na senha, use codificação adequada na URL. Os instaladores usam senhas hexadecimais para evitar ambiguidade.

Execute pytest com TEST_DATABASE_URL e TEST_AUTH_DATABASE_URL apontando exclusivamente para um banco MariaDB descartável. A suíte realiza downgrade e apaga tabelas desse banco. SQLite serve aos testes unitários, mas não substitui a integração MariaDB. CI usa MariaDB 11.4. Teste de operação: `./operations/Test-Operations.ps1`, com projeto e volume descartáveis próprios.

Referências: [SQLAlchemy MariaDB](https://docs.sqlalchemy.org/en/20/dialects/mysql.html) e [imagem oficial](https://hub.docker.com/_/mariadb).
