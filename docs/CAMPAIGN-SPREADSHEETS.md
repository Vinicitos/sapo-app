# Preencher campanhas por planilha / Fill campaigns using spreadsheets

Na página de uma campanha de phishing ou treinamento, abra **Informações da campanha → Preencher por planilha**. O download usa os dados atuais do rascunho e as pessoas ativas cadastradas na empresa; participantes já selecionados são mantidos mesmo se estiverem inativos.

1. Baixe o modelo do tipo de campanha. O arquivo é CSV UTF-8, compatível com Excel e LibreOffice.
2. No topo, preencha Título, Data, Data final, Responsável, Status, Data de conclusão, Tema e Evidência. Os dados gerais aparecem uma só vez. A coluna Orientações informa formatos de data e opções de status.
3. Na seção Participantes e medições, remova as linhas de quem não participa. Nome e Setor são referências do cadastro; o e-mail identifica a pessoa. A importação não cria nem edita colaboradores.
4. Phishing: preencha Entregues, Abertos, Clicados, QR Code escaneado, Respondidos, Anexo aberto, Macro habilitada, Dados informados, Reportados e Falha de entrega com Sim ou Não. Treinamento: apenas Concluiu ou Não concluiu. Células vazias permanecem Sem medição.
5. Salve como CSV UTF-8 e escolha **Importar planilha preenchida**. Confira a prévia, incluindo os dados gerais e todos os participantes. Erros mostram linha, campo e orientação; corrija o arquivo e importe novamente.
6. Clique **Aplicar ao rascunho**. Isso substitui os dados gerais e os participantes do rascunho; não grava o banco. Revise exceções e clique **Salvar** na campanha para concluir. Ao editar uma campanha existente, a revisão otimista continua impedindo sobrescrita de uma edição concorrente.

Datas aceitas: `DD/MM/AAAA` ou `AAAA-MM-DD`. Status: Planejada, Em andamento, Bloqueada, Concluída ou Arquivada. O modelo em inglês usa os rótulos da interface; os valores internos também são aceitos na importação. Limites: 1 MB, UTF-8 e até 1.000 participantes. Não altere a linha SAPO, a estrutura das seções ou os títulos das colunas. Separadores ponto e vírgula e vírgula são aceitos; aspas protegem textos com separadores ou quebras de linha.

São recusados e-mails desconhecidos na empresa, participantes duplicados, valores de medição inválidos, datas inconsistentes e eventos incompatíveis. Interações positivas exigem entrega confirmada; falha de entrega não pode coexistir com entrega confirmada. Macros exigem anexo aberto; dados informados exigem clique, QR Code ou anexo. Não se inferem eventos não registrados. Campos textuais exportados com aparência de fórmula recebem proteção; nenhuma fórmula ou macro do arquivo é executada.

A prévia é somente leitura e protegida pelas mesmas regras de autenticação, empresa, maturidade respondida e público cadastrado das campanhas. A gravação final usa a API existente, que revalida os IDs e os valores e captura os dados atuais das pessoas e setores. Não há novas tabelas ou dependências.

## English

Open **Campaign information → Fill using a spreadsheet** on a phishing or training campaign. Download the UTF-8 CSV template with current draft fields and registered active people; already selected inactive participants are retained. Fill the campaign metadata once at the top, then fill participant observations. Remove non-participants. Email identifies the registered person; names and departments are references and do not update employee records.

Phishing supports delivery, opens, clicks, QR scans, replies, attachments, macros, data entry, reports and bounces. Use Yes/No. Training uses Completed/Not completed only. Blanks remain Not measured. Accepted dates are DD/MM/YYYY or YYYY-MM-DD; the template lists status choices. Preserve the file structure and headers and save as UTF-8 CSV.

Import the completed file, review metadata and participant results, correct any row/field errors, then click **Apply to draft**. This replaces the draft fields and participants but does not save the campaign. Click **Save** after reviewing. Existing revision and company checks still apply. Limits are 1 MB and 1,000 participants. Unknown emails, duplicates, invalid values and inconsistent events are rejected. No formulas or macros are executed; preview never creates or edits employee or campaign records.
