# Campanhas de conscientização — participantes

Primeira entrega: definir o público a partir da importação de colaboradores. A área aparece entre Avaliação de maturidade e Biblioteca do framework, com interface PT-BR/EN. É liberada após todas as respostas de maturidade estarem salvas; a API também exige esse diagnóstico. A criação/execução de campanhas continua como próxima entrega.

## Modelo e preenchimento

Use **Baixar modelo da planilha**. O arquivo é CSV UTF-8 com cabeçalho e sem pessoas fictícias. Pode ser aberto no Excel ou LibreOffice. Preencha e salve como CSV UTF-8; arquivos XLSX/XLSM não são aceitos nesta entrega.

| Português | Inglês | Conteúdo |
|---|---|---|
| nome | name | Nome do colaborador, até 200 caracteres |
| email | email | E-mail válido e único na empresa |
| data_entrada | joined_on | Data de entrada na empresa: DD/MM/AAAA ou AAAA-MM-DD, até hoje |
| setor | department | Nome do setor, até 200 caracteres |

Aceita vírgula ou ponto e vírgula, cabeçalhos PT-BR/EN e BOM UTF-8. Até 1 MB e 1.000 linhas preenchidas. Não inclua colunas adicionais. Linhas vazias são ignoradas.

## Prévia e confirmação

Selecionar o arquivo gera uma prévia sem gravar dados. Cada linha mostra campos normalizados e erros. Datas são normalizadas internamente para ISO; e-mails ficam em minúsculas. Setores são associados sem diferenciar maiúsculas/minúsculas; nomes ambíguos existentes geram erro. Novos setores aparecem na prévia e só são criados ao confirmar.

Corrija todas as linhas antes de confirmar. A confirmação revalida o arquivo e o estado do cadastro, compara o digest da prévia e grava setores/colaboradores em uma transação. Nenhuma gravação parcial ou alteração de pessoas existentes. E-mails duplicados no arquivo ou já cadastrados impedem a importação. Uma segunda confirmação não duplica pessoas.

Os registros são colaboradores, não usuários de login. São criados ativos. Pessoas preexistentes continuam preservadas e podem aparecer com data Não informado; nenhuma data histórica é inferida.

## Persistência e acesso

Migration 0011 acrescenta employees.joined_on, Date nullable, para preservar registros antigos. A nova importação exige data. Rotas próprias /organizations/{id}/awareness/participants (GET), /preview e /import (POST) verificam sessão administrativa, empresa e respostas de maturidade. As outras rotas operacionais continuam pausadas. Não há envio de e-mail ou integração externa nesta etapa.

A prévia fica no navegador durante a navegação pela aplicação; descarte ou confirme antes de sair. Recarregar perde a prévia, com aviso de alterações. A lista cadastrada é recarregada do banco.

## Após a confirmação / After confirmation

A confirmação abre Visão geral e libera os cinco painéis contextuais de campanhas. Consulte [CAMPAIGN-DASHBOARDS.md](CAMPAIGN-DASHBOARDS.md) para registros, fórmulas, cobertura e cronograma.

Confirmation opens Overview and enables the five contextual campaign pages. See the dashboard guide for measurements, coverage and schedule.
