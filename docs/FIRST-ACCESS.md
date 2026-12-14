# Primeiro acesso e criação de conta

**Escopo atual:** avaliação de maturidade, resultados e biblioteca. As capacidades adicionais descritas neste documento estão pausadas. Consulte [MATURITY-FIRST.md](MATURITY-FIRST.md).


A tela inicial de quem está sem sessão oferece **Criar conta**, em português e inglês.

## Instalação nova

Informe empresa, nome, e-mail, senha de pelo menos 12 caracteres e confirmação. O SAPO cria a empresa e a primeira conta administrativa em uma transação e abre o programa. O cadastro inicial só funciona uma vez; não substitui uma empresa existente.

## Empresa já configurada

Informe nome, e-mail, senha e confirmação. A conta fica pendente, sem membership e sem sessão. Um administrador entra em **Usuários → Cadastros aguardando aprovação**, confere a pessoa e escolhe **Aprovar acesso**. A aprovação concede o mesmo acesso administrativo das demais contas desta versão. Depois, a pessoa usa **Já tenho uma conta** e entra com a senha escolhida.

**Recusar cadastro** remove apenas a solicitação pendente e sua credencial; não altera usuários já aprovados. A pessoa pode se cadastrar novamente. Nunca aprove solicitantes desconhecidos. Até 100 solicitações podem aguardar revisão; novas solicitações são recusadas enquanto a fila estiver cheia.

Quem já tem conta pode escolher **Já tenho uma conta** diretamente. Se perdeu a senha do administrador, siga a recuperação pelo console em [COMO-RODAR.md](COMO-RODAR.md); criar outro cadastro não recupera nem substitui essa conta.

## Contratos e persistência

- `POST /auth/setup`: empresa e administrador iniciais; fecha após configuração.
- `POST /auth/register`: nome, e-mail e senha; 201 com `pending_approval`, sem emitir cookie.
- `GET /organizations/{id}/users/requests`: fila privada da empresa.
- `POST /organizations/{id}/users/requests/{user_id}/approve`: adiciona membership administrativo e remove a solicitação atomicamente.
- `POST /organizations/{id}/users/requests/{user_id}/reject`: remove solicitação, credencial e usuário ainda pendente atomicamente.

Todas as escritas exigem o cabeçalho habitual. Aprovação/recusa exigem sessão administrativa e escopo da empresa. A migração 0009 adiciona `signup_requests`, sem alterar contas, senhas ou avaliações existentes. As senhas usam scrypt. Login verifica aprovação antes de emitir sessão. Backup inclui as solicitações; restauração continua revogando sessões.

## Verificação

Testes de contrato cobrem instalação vazia, validação, confirmação visual de senha, e-mail duplicado normalizado, ausência de sessão/membership antes da aprovação, autorização, escopo de empresa, aprovação única, recusa e novo cadastro. Migração verificada por upgrade, comparação de esquema e downgrade em MariaDB; interface inicial verificada em PT/EN.
