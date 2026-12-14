import { useEffect, useState, type FormEvent } from 'react';
import { request } from './api';
import { useI18n } from './i18n';
import { PasswordChange } from './PasswordChange';

type Account = { id: number; name: string; email: string; role: 'admin' };
export function Accounts({ organization, visible, onDirty, otherDirty = false, onSignedOut = () => {} }: { organization: number; visible: boolean; onDirty: (value: boolean) => void; otherDirty?: boolean; onSignedOut?: () => void }) {
  const { t } = useI18n();
  const [accounts, setAccounts] = useState<Account[]>([]);
  const [pending, setPending] = useState<Omit<Account, 'role'>[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [dirty, setDirty] = useState(false);
  const [passwordDirty, setPasswordDirty] = useState(false);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');
  const [refresh, setRefresh] = useState(0);
  const base = `/organizations/${organization}/users`;
  useEffect(() => {
    onDirty(dirty || passwordDirty);
    const guard = (event: BeforeUnloadEvent) => { if (dirty || passwordDirty) event.preventDefault(); };
    window.addEventListener('beforeunload', guard);
    return () => window.removeEventListener('beforeunload', guard);
  }, [dirty, passwordDirty, onDirty]);
  useEffect(() => {
    if (!visible) return;
    const controller = new AbortController(); setLoading(true);
    Promise.all([request<Account[]>(base, { signal: controller.signal }), request<Omit<Account, 'role'>[]>(base + '/requests', { signal: controller.signal })]).then(([users, requests]) => { setAccounts(users); setPending(requests); }).catch(e => { if (!controller.signal.aborted) setError(e.message); }).finally(() => { if (!controller.signal.aborted) setLoading(false); });
    return () => controller.abort();
  }, [base, visible, refresh]);
  async function create(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const fields = new FormData(form);
    setError(''); setNotice('');
    if (fields.get('password') !== fields.get('confirm')) { setError('As senhas não coincidem.'); return; }
    setSaving(true);
    try {
      await request<Account>(base, { method: 'POST', body: JSON.stringify({ name: fields.get('name'), email: fields.get('email'), password: fields.get('password') }) });
      form.reset(); setDirty(false); setNotice('Usuário criado. Já pode entrar com seu e-mail e senha.'); setRefresh(n => n + 1);
    } catch (e) { setError((e as Error).message); }
    finally { setSaving(false); }
  }
  async function review(id: number, approve: boolean) {
    setSaving(true); setError(''); setNotice('');
    try {
      await request(`${base}/requests/${id}/${approve ? 'approve' : 'reject'}`, { method: 'POST' });
      setNotice(approve ? 'Acesso aprovado. A pessoa já pode entrar com sua senha.' : 'Solicitação recusada. O cadastro pendente foi removido.');
      setRefresh(n => n + 1);
    } catch (e) { setError((e as Error).message); }
    finally { setSaving(false); }
  }
  return <>
    <div className="page-title"><div><h1>{t('Usuários')}</h1><p>{t('Crie contas para o time acessar o SAPO.')}</p></div></div>
    {error && <p role="alert" className="error">{t(error)}</p>}
    {notice && <p role="status">{t(notice)}</p>}
    <section aria-labelledby="pending-title"><h2 id="pending-title">{t('Cadastros aguardando aprovação')}</h2>
      <p>{t('Aprovar concede acesso administrativo à empresa. Confira quem solicitou antes de aprovar.')}</p>
      {loading ? <p role="status">{t('Carregando…')}</p> : pending.length ? <div className="diagnostic-items">{pending.map(account => <article key={account.id}><h3>{account.name}</h3><p>{account.email}</p><div className="action-buttons"><button className="primary" disabled={saving || passwordDirty} onClick={() => review(account.id, true)} aria-label={`${t('Aprovar acesso')}: ${account.email}`}>{t('Aprovar acesso')}</button><button disabled={saving || passwordDirty} onClick={() => { if (window.confirm(t('Recusar e remover este cadastro pendente?'))) void review(account.id, false); }} aria-label={`${t('Recusar cadastro')}: ${account.email}`}>{t('Recusar cadastro')}</button></div></article>)}</div> : <p>{t('Nenhum cadastro pendente.')}</p>}
    </section>
    <section className="action-form"><h2>{t('Criar usuário')}</h2>
      <p>{t('Nesta versão, todos os usuários têm acesso administrativo à empresa: avaliações, ações e criação de contas.')}</p>
      <form onSubmit={create} onChange={() => { setDirty(true); setNotice(''); }}>
        <fieldset disabled={saving || passwordDirty}><label>{t('Nome')}<input name="name" required maxLength={200} autoComplete="name" /></label>
          <label>{t('E-mail')}<input name="email" type="email" required maxLength={254} autoComplete="off" /></label>
          <label>{t('Senha')}<input name="password" type="password" required minLength={12} maxLength={128} autoComplete="new-password" /></label>
          <p className="caption">{t('Use pelo menos 12 caracteres.')}</p>
          <label>{t('Confirmar senha')}<input name="confirm" type="password" required minLength={12} maxLength={128} autoComplete="new-password" /></label>
          <div className="action-buttons"><button className="primary">{t(saving ? 'Salvando…' : 'Criar usuário')}</button><button type="reset" onClick={() => { setDirty(false); setError(''); setNotice(''); }}>{t('Limpar formulário')}</button></div>
        </fieldset>
      </form>
    </section>
    <section><h2>{t('Usuários com acesso')}</h2>{loading ? <p role="status">{t('Carregando…')}</p> : <div className="diagnostic-items">{accounts.map(account => <article key={account.id}><h3>{account.name}</h3><p>{account.email}</p><p>{t('Administrador')}</p></article>)}</div>}</section>
    <PasswordChange blocked={otherDirty || dirty || saving} onDirty={setPasswordDirty} onSignedOut={onSignedOut} />
  </>;
}
