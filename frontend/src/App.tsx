import { Modal } from './Modal';
import { useEffect, useState, type FormEvent } from 'react';
import { request } from './api';
import { useI18n } from './i18n';
import { MaturityWorkspace } from './MaturityHome';

export type Identity = { user_id: number; name: string; company: string; organization_id: number };

export function Access({ configured, onAccess }: { configured: boolean; onAccess: () => void }) {
  const { t } = useI18n();
  const login = configured;
  const [recovery,setRecovery]=useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const data = Object.fromEntries(new FormData(form));
    if (!login && data.password !== data.confirm) { setError('As senhas não coincidem.'); return; }
    setBusy(true); setError('');
    try { await request(`/auth/${login ? 'login' : 'setup'}`, { method: 'POST', body: JSON.stringify(data) }); form.reset(); onAccess(); }
    catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }
  return <section className="access-card"><p className="eyebrow">{t(login ? 'Entrar' : 'Primeiro acesso')}</p>
    <h1>{t(login ? 'Bem-vindo ao SAPO.' : 'Crie sua conta no SAPO.')}</h1>
    <p>{t(login ? 'Acesse para continuar o programa da sua empresa.' : configured ? 'Cadastre seu acesso. Um administrador da empresa deverá aprová-lo antes de você entrar.' : 'Crie sua conta de administrador e configure sua empresa para começar.')}</p>
    <form key={login ? 'login' : 'register'} onSubmit={submit}>
      {!login && <>{!configured && <><label htmlFor="company">{t('Nome da empresa')}</label><input id="company" name="company" required maxLength={200} autoComplete="organization" /></>}
        <label htmlFor="admin-name">{t('Seu nome')}</label><input id="admin-name" name="name" required maxLength={200} autoComplete="name" /></>}
      <label htmlFor="email">{t('E-mail')}</label><input id="email" name="email" type="email" required maxLength={254} autoComplete="username" />
      <label htmlFor="password">{t('Senha')}</label><input id="password" name="password" type="password" required minLength={login ? 1 : 12} maxLength={128} autoComplete={login ? 'current-password' : 'new-password'} />
      {!login && <><p className="caption">{t('Use pelo menos 12 caracteres.')}</p><label htmlFor="confirm">{t('Confirmar senha')}</label><input id="confirm" name="confirm" type="password" required minLength={12} maxLength={128} autoComplete="new-password" /></>}
      {error && <p role="alert" className="error">{t(error)}</p>}
      <button className="primary" disabled={busy}>{t(busy ? 'Carregando…' : login ? 'Entrar' : 'Criar conta')}</button>
    </form>
    {login&&<button className="text-button" onClick={()=>setRecovery(true)}>{t('Esqueci minha senha')}</button>}
    {recovery&&<Modal title={t('Recuperar acesso')} onClose={()=>setRecovery(false)}><p>{t('Por ser uma instalação local, a recuperação é feita no computador que hospeda o SAPO. Não enviamos links por e-mail.')}</p><ol><li>{t('Peça ajuda ao responsável pela instalação.')}</li><li>{t('No Windows, execute Recover-Admin.ps1 na pasta do SAPO e siga as instruções para definir uma nova senha.')}</li><li>{t('Depois, volte a esta página e entre com a nova senha. As sessões anteriores serão encerradas; seus dados serão preservados.')}</li></ol></Modal>}
    
  </section>;
}


export function TopBar({ page, authenticated, dirty, ready = false, campaignReady = false, logout }: { page: string; authenticated: boolean; dirty: boolean; ready?: boolean; campaignReady?: boolean; logout: () => void }) {
 const { t, language, setLanguage } = useI18n();
 const [open, setOpen] = useState(false);
 const maturityOpen = page !== 'library' && page !== 'campaigns';
 const links = [['home','resultados','Resultados','01'],['actions','plano-acao','Plano de ação','02'],['evolution','evolucao','Evolução','03']];
 return <header className={authenticated ? 'app-sidebar' : 'top-bar'}>
  <a className="sidebar-brand" href={authenticated ? '#avaliacao' : '#'} aria-label="SAPO"><img src="/sapo-logo.svg" alt="" width="48" height="48"/><span><strong>SAPO<span className="brand-dot">.</span></strong><small>Security Awareness Program<br/>Open-source</small></span></a>
  {authenticated && <><p className="nav-caption">{t('SEU DIAGNÓSTICO')}</p><button className="menu-toggle" aria-expanded={open} aria-controls="app-navigation" onClick={() => setOpen(o => !o)}>{t(open ? 'Fechar menu' : 'Abrir menu')}</button><nav id="app-navigation" className={open ? 'sidebar-nav open' : 'sidebar-nav'} aria-label={t('Áreas do SAPO')}><a href="#avaliacao" className={page==='assessment'?'active nav-parent':'nav-parent'} aria-current={page==='assessment'?'page':undefined} aria-expanded={maturityOpen} aria-controls="maturity-subnavigation" onClick={()=>setOpen(false)}>{t('Avaliação de maturidade')}</a><div id="maturity-subnavigation" hidden={!maturityOpen}><div className="nav-children">{links.map(([key,hash,label,number]) => !ready ? <span key={key} className="nav-disabled" aria-disabled="true"><span>{number}</span>{t(label)}</span> : <a key={key} href={`#${hash}`} className={page === key ? 'active' : ''} aria-current={page === key ? 'page' : undefined} onClick={() => setOpen(false)}><span>{number}</span>{t(label)}</a>)}</div>{!ready && <small className="nav-hint">{t('Após o questionário')}</small>}</div>{ready?<a href="#campanhas" className={page==='campaigns'?'active':''} aria-current={page==='campaigns'?'page':undefined} onClick={()=>setOpen(false)}>{t('Campanhas de conscientização')}</a>:<span className="nav-disabled" aria-disabled="true">{t('Campanhas de conscientização')}</span>}{page==='campaigns'&&campaignReady&&<div className="nav-children campaign-subnavigation">{[['visao-geral','Visão geral'],['risco','Risco'],['cronograma','Cronograma'],['phishing','Campanhas de phishing'],['treinamento','Campanhas de treinamento']].map(([hash,label])=><a key={hash} href={`#campanhas/${hash}`} className={(window.location.hash===`#campanhas/${hash}`||window.location.hash.startsWith(`#campanhas/${hash}/`))||hash==='visao-geral'&&window.location.hash==='#campanhas'?'active':''} aria-current={(window.location.hash===`#campanhas/${hash}`||window.location.hash.startsWith(`#campanhas/${hash}/`))?'page':undefined} onClick={()=>setOpen(false)}>{t(label)}</a>)}</div>}<a href="#biblioteca" className={page==='library' ?'active':''} aria-current={page==='library'?'page':undefined} onClick={()=>setOpen(false)}>{t('Biblioteca do framework')}</a></nav></>}
  <div className="sidebar-tools"><label className="sr-only" htmlFor="app-language">{t('Idioma')}</label><select id="app-language" value={language} onChange={e => setLanguage(e.target.value as 'en'|'pt-BR')}><option value="pt-BR">PT</option><option value="en">EN</option></select>{authenticated && <button disabled={dirty} onClick={logout}>{t('Sair')}</button>}</div>
 </header>;
}

export function App() {
 const { t } = useI18n();
 const [configured, setConfigured] = useState<boolean | null>(null);
 const [identity, setIdentity] = useState<Identity | null>(null);
 const [busy, setBusy] = useState(true);
 const [error, setError] = useState('');
 const [refresh, setRefresh] = useState(0);
 useEffect(() => {
  const controller = new AbortController(); setBusy(true); setError('');
  request<{configured:boolean}>('/auth/status', {signal:controller.signal}).then(async status => {
   setConfigured(status.configured);
   if (status.configured) {
    try { setIdentity(await request<Identity>('/auth/me', {signal:controller.signal})); }
    catch(e) { if ((e as {status?:number}).status !== 401) throw e; setIdentity(null); }
   } else setIdentity(null);
  }).catch(e => {if (!controller.signal.aborted) setError(e.message);}).finally(() => {if (!controller.signal.aborted) setBusy(false);});
  return () => controller.abort();
 }, [refresh]);
 async function logout() {
  setError('');
  try { await request('/auth/logout', {method:'POST'}); setIdentity(null); }
  catch(e) {setError((e as Error).message);}
 }
 if (identity && !busy) return <MaturityWorkspace key={identity.user_id} identity={identity} logout={logout} accessError={error}/>;
 return <div className="app-shell"><TopBar page="access" authenticated={false} dirty={false} logout={logout}/><main id="main-content">
  {error && <p role="alert" className="error">{t(error)} <button onClick={() => setRefresh(n => n+1)}>{t('Tentar novamente')}</button></p>}
  {busy ? <p role="status">{t('Carregando…')}</p> : configured !== null && <Access configured={configured} onAccess={() => setRefresh(n => n+1)}/>}
  <footer>SAPO · Security Awareness Program Open-source</footer>
 </main></div>;
}
