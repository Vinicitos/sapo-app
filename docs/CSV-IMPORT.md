# Importar colaboradores por CSV

**Escopo atual:** avaliação de maturidade, resultados e biblioteca. As capacidades adicionais descritas neste documento estão pausadas. Consulte [MATURITY-FIRST.md](MATURITY-FIRST.md).


Em **Pessoas e setores → Importar colaboradores**, selecione um arquivo ou cole seu conteúdo. Use UTF-8 (BOM aceito), vírgula ou ponto e vírgula, até 1 MB/1.000 colaboradores. Baixar modelo CSV entrega somente o cabeçalho, sem dados pessoais.

Colunas obrigatórias: `nome,email,setor`; opcional: `ativo`. Também são aceitos `name,email,department,active` e `e-mail`. Não inclua colunas adicionais ou duplicadas. Aspas permitem vírgulas/quebras de linha em campos. Linhas vazias são ignoradas.

Nome deve ter 1–200 caracteres; e-mail válido até 254, normalizado para minúsculas. Setor precisa existir nesta empresa; nomes são comparados sem diferenciar maiúsculas/minúsculas, e nomes ambíguos são recusados. Ativo ausente vale true. Valores aceitos: sim/não, yes/no, true/false, 1/0, ativo/inativo ou active/inactive. Coluna ativo presente deve ser preenchida.

Clique **Validar e visualizar**: veja linha, nome, e-mail, setor, ativo e erros. Prévia não grava dados. E-mails existentes ou repetidos no arquivo são recusados. Corrija todo o arquivo e valide de novo; **Confirmar importação** fica disponível somente com todas as linhas válidas. Não existe importação parcial, atualização de colaboradores existentes, criação automática de setores ou de contas de login.

A confirmação repete a validação no servidor e compara a prévia. Se setores/cadastros mudaram, valide novamente. Transação e unicidade garantem tudo ou nada, incluindo conflito com um cadastro concorrente. Reenviar o mesmo arquivo após importá-lo não duplica colaboradores.

API: POST `/organizations/{organization_id}/employees/import/preview` recebe `content`; confirmação POST `/employees/import` recebe o mesmo conteúdo e `digest` retornado. Sessão, empresa e proteção de escrita obrigatórias. O digest identifica a prévia; não é uma assinatura nem substitui autorização. Não são executadas fórmulas, macros ou instruções contidas no CSV. Arquivo bruto não é armazenado; registros importados entram no backup normal.
