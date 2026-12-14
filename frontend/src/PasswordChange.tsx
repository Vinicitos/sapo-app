import { useState, type FormEvent } from 'react';
import { request } from './api';
import { useI18n } from './i18n';

export function PasswordChange({ blocked, onDirty, onSignedOut }: { blocked: boolean; onDirty: (value: boolean) => void; onSignedOut: () => void }) {
  const { t } = useI18n();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); if (blocked || busy) return;
    const form = event.currentTarget, fields = new FormData(form);
    setError('');
    if (fields.get('new_password') !== fields.get('confirm')) { setError('As senhas não coincidem.'); return; }
    setBusy(true);
    try {
      await request('/auth/password', { method: 'POST', body: JSON.stringify({ current_password: fields.get('current_password'), new_password: fields.get('new_password') }) });
      form.reset(); onDirty(false); onSignedOut();
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }
  return <section className="action-form"><h2>{t('Minha senha')}</h2>
    <p>{t('Confirme sua senha atual para escolher uma nova. Todas as sessões da sua conta serão encerradas; entre novamente depois de salvar.')}</p>
    {blocked && <p role="status">{t('Salve ou descarte os outros formulários antes de trocar a senha.')}</p>}
    {error && <p role="alert" className="error">{t(error)}</p>}
    <form onSubmit={save} onChange={() => onDirty(true)}><fieldset disabled={busy || blocked}>
      <label>{t('Senha atual')}<input type="password" name="current_password" required maxLength={128} autoComplete="current-password" /></label>
      <label>{t('Nova senha')}<input type="password" name="new_password" required minLength={12} maxLength={128} autoComplete="new-password" /></label>
      <p className="caption">{t('Use pelo menos 12 caracteres.')}</p>
      <label>{t('Confirmar nova senha')}<input type="password" name="confirm" required minLength={12} maxLength={128} autoComplete="new-password" /></label>
      <div className="action-buttons"><button className="primary">{t(busy ? 'Salvando…' : 'Trocar minha senha')}</button><button type="reset" onClick={() => { onDirty(false); setError(''); }}>{t('Limpar formulário')}</button></div>
    </fieldset></form>
  </section>;
}
