import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { english } from './translations';

export type Language = 'pt-BR' | 'en';
const Context = createContext({ language: 'pt-BR' as Language, setLanguage: (_: Language) => {}, t: (text: string) => text });
export function I18n({ children }: { children: ReactNode }) {
  const [language, setLanguage] = useState<Language>(() => localStorage.getItem('sapo-language') === 'en' ? 'en' : 'pt-BR');
  useEffect(() => { localStorage.setItem('sapo-language', language); document.documentElement.lang = language; }, [language]);
  return <Context.Provider value={{ language, setLanguage, t: text => language === 'en' ? english[text] ?? text : portugueseErrors[text] ?? text }}>{children}</Context.Provider>;
}
export const useI18n = () => useContext(Context);
const portugueseErrors: Record<string, string> = {
 campaign_sheet_size:'Use um arquivo CSV UTF-8 de até 1 MB.',
 campaign_sheet_format:'Preserve a estrutura do modelo e use o tipo correto de campanha.',
 campaign_sheet_columns:'Preserve os títulos das colunas de participantes e a quantidade de células de cada linha.',
 campaign_sheet_person:'Este e-mail não corresponde a uma pessoa cadastrada nesta empresa.',
 campaign_sheet_duplicate:'E-mail de participante repetido.',
 campaign_sheet_value:'Confira este valor, os campos obrigatórios e as datas da campanha.',
 campaign_sheet_limit:'A planilha aceita até 1.000 participantes.',
 campaign_sheet_empty:'Inclua pelo menos um participante cadastrado.',
 campaign_sheet_date:'Use uma data válida em DD/MM/AAAA ou AAAA-MM-DD.',
 participants_required: 'Importe colaboradores antes de acessar os painéis de campanhas.',
 participants_headers_invalid: 'Use as colunas nome, email, data_entrada e setor.',
 participants_date_invalid: 'Informe uma data de entrada válida (DD/MM/AAAA ou AAAA-MM-DD), até hoje.',
 participants_department_invalid: 'Informe um setor com até 200 caracteres.',
 participants_department_ambiguous: 'Há mais de um setor com este nome. Peça ao administrador para revisar.',
 participants_file_invalid: 'Selecione um arquivo CSV. No Excel ou LibreOffice, salve a planilha como CSV UTF-8.',

 feature_disabled: 'Esta função está pausada. O SAPO está focado na avaliação de maturidade.',
 assessment_required: 'Responda e salve todas as perguntas de maturidade antes de consultar o resultado.',
 account_pending: 'Sua conta aguarda aprovação de um administrador.',
 setup_required: 'Configure a empresa antes de cadastrar outras contas. Recarregue a página.',
 registration_full: 'A fila de cadastros está cheia. Peça a um administrador para revisá-la.',
 signup_not_found: 'Este cadastro já foi revisado ou não está disponível.',

 record_period_invalid: 'Confira as datas de início, fim e conclusão.', record_completion_required: 'Informe a data de conclusão antes de concluir a atividade.', record_events_invalid: 'Confira a entrega e os eventos: falha de entrega não permite interações; macros exigem anexo aberto e dados informados exigem clique, QR Code ou anexo.',
 record_employee_invalid: 'Selecione colaboradores desta empresa.', record_changed: 'O registro mudou. Descarte o rascunho e recarregue antes de salvar.',
  csv_too_large: 'O CSV deve ter até 1 MB.', csv_too_many_rows: 'Use no máximo 1.000 colaboradores por importação.',
  csv_headers_invalid: 'Use as colunas nome, email, setor e, opcionalmente, ativo.', csv_invalid: 'CSV inválido. Confira o cabeçalho, as aspas e o separador.', csv_empty: 'O CSV não contém colaboradores.',
  csv_columns_invalid: 'Quantidade de colunas incorreta.', csv_department_invalid: 'Setor não cadastrado ou nome ambíguo.', csv_active_invalid: 'Ativo deve ser sim/não, true/false ou 1/0.', csv_person_invalid: 'Confira o nome e o e-mail.', csv_duplicate_email: 'E-mail repetido neste arquivo.', csv_email_exists: 'E-mail já cadastrado na empresa.', csv_preview_changed: 'Os dados mudaram desde a prévia. Valide o arquivo novamente.', csv_fix_errors: 'Corrija todas as linhas antes de importar.', csv_encoding_invalid: 'Salve o arquivo CSV com codificação UTF-8.',
  plan_assessment_invalid: 'Selecione uma avaliação desta empresa.', plan_not_found: 'Planejamento não encontrado.', plan_changed: 'O planejamento mudou. Descarte o rascunho e carregue a versão atual antes de salvar.', plan_dates_invalid: 'Confira o período do programa e as datas das atividades.', plan_schedule_required: 'Adicione uma atividade antes de marcar como planejado.',
  current_password_incorrect: 'A senha atual está incorreta.', password_unchanged: 'Escolha uma senha diferente da atual.',
  account_conflict: 'Já existe uma conta com esse e-mail.',
  session_required: 'Entre novamente para continuar.', invalid_credentials: 'E-mail ou senha incorretos.',
  setup_complete: 'A empresa já foi configurada. Entre com sua conta.', setup_conflict: 'Não foi possível configurar. Verifique os dados e tente novamente.',
  login_locked: 'Muitas tentativas. Aguarde cinco minutos e tente novamente.', access_denied: 'Você não tem permissão para acessar.',
  invalid_request: 'Recarregue a página e tente novamente.', company_not_found: 'Empresa não encontrada.', operation_failed: 'Não foi possível concluir a operação. Revise os dados e tente novamente.',
};
