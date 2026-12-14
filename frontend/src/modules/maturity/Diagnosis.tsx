import { useEffect, useId, useRef, useState, type FormEvent } from 'react';
import Markdown from 'react-markdown';
import { Results } from './Results';
import remarkGfm from 'remark-gfm';
import { assessmentPath, request, type Question, type Summary } from '../../api';
import { useI18n } from '../../i18n';
import { questionsEnglish } from '../../questions-en';

type Item = Question & { state: 'unanswered' | 'review' | 'reported_complete' };
type Diagnostic = { status: string; scoring_status: string; assessment_id: number; assessment_revision: number; domains: { id: number; name: string; counts: Record<Item['state'], number>; questions: Item[] }[] };
type Action = { id: number; question_id: number; title: string; description: string; responsible: string; priority: string; due_date: string | null; status: string; evidence: string; revision: number; answer_snapshot: string; document_id: string; assessment_revision: number };
type Material = { id: string; markdown: string; sha256: string; commit: string };
const statuses: Record<string, string> = { planned: 'Planejada', in_progress: 'Em andamento', done: 'Concluída', cancelled: 'Cancelada' };
const states: Record<string, string> = { unanswered: 'Sem resposta', review: 'Pontos para revisar', reported_complete: 'Conclusão declarada' };

function ActionForm({ action, item, base, revision, onSaved, onCancel, onDirty }: { action: Action | null; item: Item; base: string; revision: number; onSaved: () => void; onCancel: () => void; onDirty: (value: boolean) => void }) {
  const { t, language } = useI18n();
  const id = useId();
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);
  const [changed, setChanged] = useState(false);
  useEffect(() => { onDirty(changed); const prevent = (event: BeforeUnloadEvent) => { if (changed) event.preventDefault(); }; window.addEventListener('beforeunload', prevent); return () => { window.removeEventListener('beforeunload', prevent); }; }, [changed, onDirty]);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setBusy(true); setError('');
    const fields = Object.fromEntries(new FormData(event.currentTarget));
    const payload = { ...fields, due_date: fields.due_date || null, ...(action ? { revision: action.revision } : { question_id: item.id, assessment_revision: revision }) };
    try { await request(`${base}/actions${action ? `/${action.id}` : ''}`, { method: action ? 'PUT' : 'POST', body: JSON.stringify(payload) }); onDirty(false); onSaved(); }
    catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }
  return <section className="action-form"><h2>{t(action ? 'Editar ação' : 'Planejar ação')} · {item.code}</h2>
    <p>{t('Defina a ação da empresa. Os materiais disponíveis são orientações gerais do programa.')}</p>
    <form onSubmit={submit} onChange={() => setChanged(true)}>
      <label htmlFor={`${id}-title`}>{t('Título da ação')}</label><input id={`${id}-title`} name="title" maxLength={200} required defaultValue={action?.title ?? ''} />
      <label htmlFor={`${id}-description`}>{t('O que será feito')}</label><textarea id={`${id}-description`} name="description" maxLength={4000} required defaultValue={action?.description ?? ''} />
      <div className="action-fields"><div><label htmlFor={`${id}-responsible`}>{t('Responsável')}</label><input id={`${id}-responsible`} name="responsible" maxLength={200} required defaultValue={action?.responsible ?? ''} /></div><div><label htmlFor={`${id}-date`}>{t('Prazo')}</label><input id={`${id}-date`} type="date" name="due_date" defaultValue={action?.due_date ?? ''} /></div></div>
      <label htmlFor={`${id}-priority`}>{t('Prioridade')}</label><select id={`${id}-priority`} name="priority" defaultValue={action?.priority ?? 'medium'}><option value="low">{t('Baixa')}</option><option value="medium">{t('Média')}</option><option value="high">{t('Alta')}</option></select>
      {!action && <><label htmlFor={`${id}-document`}>{t('Material de apoio')}</label><select id={`${id}-document`} name="document_id" defaultValue={`${language === 'en' ? 'en' : 'pt'}-getting-started`}>
        <option value="pt-getting-started">Como começar · PT</option><option value="en-getting-started">Getting started · EN</option><option value="pt-lifecycle">Ciclo de vida e estrutura · PT</option><option value="en-lifecycle">Lifecycle and structure · EN</option>
      </select></>}
      <label htmlFor={`${id}-status`}>{t('Status da ação')}</label><select id={`${id}-status`} name="status" defaultValue={action?.status ?? 'planned'}>{Object.entries(statuses).map(([value, label]) => <option value={value} key={value}>{t(label)}</option>)}</select>
      <label htmlFor={`${id}-evidence`}>{t('Evidência da ação')}</label><textarea id={`${id}-evidence`} name="evidence" maxLength={4000} defaultValue={action?.evidence ?? ''} /><p className="caption">{t('Para concluir, registre a evidência do que foi realizado.')}</p>
      {error && <p role="alert" className="error">{t(error)}</p>}
      <div className="action-buttons"><button className="primary" disabled={busy}>{t(busy ? 'Salvando…' : 'Salvar ação')}</button><button type="button" disabled={busy} onClick={() => { onDirty(false); onCancel(); }}>{t('Cancelar edição')}</button></div>
    </form>
  </section>;
}

export function Diagnosis({ organization, visible, onDirty }: { organization: number; visible: boolean; onDirty: (value: boolean) => void }) {
  const { t, language } = useI18n();
  const [diagnosis, setDiagnosis] = useState<Diagnostic | null>(null);
  const [actions, setActions] = useState<Action[]>([]);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [refresh, setRefresh] = useState(0);
  const [history, setHistory] = useState<Summary[]>([]);
  const [selectedAssessment, setSelectedAssessment] = useState('');
  const [filter, setFilter] = useState('review');
  const [domain, setDomain] = useState('');
  const [plansOnly, setPlansOnly] = useState(false);
  const [form, setForm] = useState<{ item: Item; action: Action | null } | null>(null);
  const [material, setMaterial] = useState<Material | null>(null);
  const formSlot = useRef<HTMLDivElement>(null);
  const materialSlot = useRef<HTMLElement>(null);
  useEffect(() => { if (form) formSlot.current?.scrollIntoView({ block: 'start' }); }, [form]);
  useEffect(() => { if (material) materialSlot.current?.scrollIntoView({ block: 'start' }); }, [material]);
  useEffect(() => {
    if (!visible) return;
    const controller = new AbortController(); setLoading(true); setError('');
    (async () => {
      const rows = await request<Summary[]>(assessmentPath(organization), { signal: controller.signal });
      if (!rows.length) { setDiagnosis(null); setActions([]); return; }
      if (!controller.signal.aborted) setHistory(rows);
      const base = assessmentPath(organization, selectedAssessment ? Number(selectedAssessment) : rows[0].id);
      const [report, plans] = await Promise.all([request<Diagnostic>(`${base}/diagnosis`, { signal: controller.signal }), request<Action[]>(`${base}/actions`, { signal: controller.signal })]);
      if (!controller.signal.aborted) { setDiagnosis(report); setActions(plans); }
    })().catch(e => { if (!controller.signal.aborted) setError(e.message); }).finally(() => { if (!controller.signal.aborted) setLoading(false); });
    return () => controller.abort();
  }, [visible, organization, refresh, selectedAssessment]);
  const base = diagnosis ? assessmentPath(organization, diagnosis.assessment_id) : '';
  const items = diagnosis?.domains.filter(d => !domain || d.id.toString() === domain).flatMap(d => d.questions.filter(q => (!filter || q.state === filter) && (!plansOnly || actions.some(a => a.question_id === q.id))).map(q => ({ ...q, domain: d.name }))) ?? [];
  async function openMaterial(action: Action) {
    setError('');
    try { setMaterial(await request<Material>(`${base}/actions/${action.id}/document`)); }
    catch (e) { setError((e as Error).message); }
  }
  return <><div className="page-title"><div><p className="eyebrow">{t('DIAGNÓSTICO E AÇÕES')}</p><h1>{t('Transforme respostas em próximos passos.')}</h1><p>{t('Revise as respostas salvas e organize o plano de ação da empresa.')}</p></div></div>
    <p className="caption">{t('Este diagnóstico descreve respostas declaradas. Revise as evidências ao planejar as ações.')}</p>
    {error && <p role="alert" className="error">{t(error)}</p>}
    {loading && <p role="status">{t('Carregando…')}</p>}
    {!loading && !diagnosis && !error && <p>{t('Inicie uma avaliação para acompanhar o diagnóstico.')} <a href="#avaliacao">{t('Avaliação de maturidade')}</a></p>}
    {!!history.length && <label>{t('Ciclo da avaliação')}<select disabled={!!form || loading} value={selectedAssessment} onChange={e => { setSelectedAssessment(e.target.value); setMaterial(null); }}><option value="">{t('Ciclo atual')}</option>{history.map(row => <option key={row.id} value={row.id}>#{row.id} · {t(row.status === 'completed' ? 'Avaliação concluída' : row.status === 'awaiting_review' ? 'Enviada para revisão' : 'Em preenchimento')}</option>)}</select></label>}
    {diagnosis && !loading && <><Results key={diagnosis.assessment_id} organization={organization} base={base} revision={diagnosis.assessment_revision} status={diagnosis.status} onComplete={() => setRefresh(n => n + 1)} /><div className="diagnostic-summary">{diagnosis.domains.map(d => <section key={d.id}><h2>{t(d.name)}</h2>{Object.entries(d.counts).map(([key, count]) => <p key={key}><strong>{count}</strong> {t(states[key])}</p>)}</section>)}</div>
      <div className="diagnostic-filters"><label>{t('Domínio')}<select value={domain} onChange={e => setDomain(e.target.value)}><option value="">{t('Todos os domínios')}</option>{diagnosis.domains.map(d => <option key={d.id} value={d.id}>{t(d.name)}</option>)}</select></label><label>{t('Filtrar respostas')}<select value={filter} onChange={e => setFilter(e.target.value)}><option value="">{t('Todas as respostas')}</option>{Object.entries(states).map(([value, label]) => <option key={value} value={value}>{t(label)}</option>)}</select></label><button disabled={loading || !!form} onClick={() => setRefresh(n => n + 1)}>{t('Atualizar diagnóstico')}</button></div>
      <button aria-pressed={plansOnly} onClick={() => { setPlansOnly(!plansOnly); setFilter(''); setDomain(''); }}>{t(plansOnly ? 'Ver diagnóstico completo' : 'Ver plano de ação')}</button>
      <div ref={formSlot}>{form && <ActionForm key={`${form.item.id}-${form.action?.revision ?? 'new'}`} item={form.item} action={form.action} base={base} revision={diagnosis.assessment_revision} onDirty={onDirty} onSaved={() => { setForm(null); setRefresh(n => n + 1); }} onCancel={() => setForm(null)} />}</div>
      {!items.length && <p>{t('Nenhuma resposta corresponde ao filtro.')}</p>}
      <div className="diagnostic-items">{items.map(item => {
        const action = actions.find(a => a.question_id === item.id);
        const text = language === 'en' ? questionsEnglish[item.code]?.text ?? item.text : item.text;
        return <article key={item.id}><p className="caption">{t(item.domain)} · {item.code}</p><h2>{text}</h2><p>{t('Resposta')}: <strong>{item.value ? t(item.value) : t('Sem resposta')}</strong></p>{item.evidence && <p className="saved-evidence">{item.evidence}</p>}
          {action ? <section className="action-preview"><h3>{action.title}</h3><p>{action.description}</p><p>{t('Prioridade')}: {t(({ low: 'Baixa', medium: 'Média', high: 'Alta' } as Record<string, string>)[action.priority])} · {t('Responsável')}: {action.responsible} · {t(statuses[action.status])}{action.due_date ? ` · ${t('Prazo')}: ${action.due_date}` : ''}</p><p className="caption">{t('Resposta ao criar a ação')}: {t(action.answer_snapshot)}</p>{action.evidence && <p className="saved-evidence">{action.evidence}</p>}<div className="action-buttons"><button disabled={!!form} onClick={() => setForm({ item, action })}>{t('Editar ação')}</button><button onClick={() => openMaterial(action)}>{t('Ler material vinculado')}</button></div></section> : item.state === 'review' && <button disabled={!!form} onClick={() => { setForm({ item, action: null }); setMaterial(null); }}>{t('Planejar ação')}</button>}
        </article>;
      })}</div>
      {material && <section ref={materialSlot} className="linked-material"><div className="action-buttons"><h2>{t('Material vinculado')}</h2><button onClick={() => setMaterial(null)}>{t('Fechar material')}</button></div><p className="caption">{material.id} · {t('Versão')}: {material.commit.slice(0,8)}</p><article className="markdown-body"><Markdown remarkPlugins={[remarkGfm]} skipHtml components={{ a: ({ href, children }) => href && /^https?:\/\//i.test(href) ? <a href={href} target="_blank" rel="noopener noreferrer">{children}</a> : <span>{children}</span>, img: ({ src, alt }) => typeof src === 'string' && /(?:Fluxo_Assessment|FluxoAssessment)\.png$/i.test(src) ? <img src="/api/v1/framework-library/assets/lifecycle-flow" alt={alt ?? t('Ciclo do programa SAPO')} /> : <span>{alt}</span> }}>{material.markdown}</Markdown></article></section>}
    </>}
  </>;
}
