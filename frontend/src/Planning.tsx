import { useEffect, useState, type FormEvent } from 'react';
import { request, type Summary } from './api';
import { useI18n } from './i18n';

type Activity = { title: string; theme: string; date: string; responsible: string; indicator: string; target: string };
type Plan = { id: number; revision: number; title: string; objectives: string; audience: string; themes: string; responsible: string; indicators: string; start_date: string; end_date: string; assessment_id: number | null; status: 'draft' | 'planned' | 'archived'; activities: Activity[] };
const activityLabels: Record<keyof Activity, string> = { title: 'Atividade', theme: 'Tema', date: 'Data', responsible: 'Responsável', indicator: 'Indicador', target: 'Meta' };
const statusLabels = { draft: 'Rascunho', planned: 'Planejado', archived: 'Arquivado' };
const textFields = [['objectives', 'Objetivos'], ['audience', 'Público'], ['themes', 'Temas'], ['indicators', 'Indicadores e metas']] as const;
export function Planning({ organization, visible, onDirty }: { organization: number; visible: boolean; onDirty: (value: boolean) => void }) {
  const { t } = useI18n();
  const [plans, setPlans] = useState<Plan[]>([]), [assessments, setAssessments] = useState<Summary[]>([]);
  const [editing, setEditing] = useState<Plan | null>(null), [activities, setActivities] = useState<Activity[]>([]);
  const [showForm, setShowForm] = useState(false);
  const [dirty, setDirty] = useState(false), [busy, setBusy] = useState(false), [loading, setLoading] = useState(true);
  const [error, setError] = useState(''), [notice, setNotice] = useState(''), [refresh, setRefresh] = useState(0);
  const base = `/organizations/${organization}/program-plans`;
  useEffect(() => { onDirty(dirty); const guard = (event: BeforeUnloadEvent) => { if (dirty) event.preventDefault(); }; window.addEventListener('beforeunload', guard); return () => window.removeEventListener('beforeunload', guard); }, [dirty, onDirty]);
  useEffect(() => {
    if (!visible) return;
    const controller = new AbortController(); setLoading(true);
    Promise.all([request<Plan[]>(base, { signal: controller.signal }), request<Summary[]>(`/organizations/${organization}/assessments`, { signal: controller.signal })]).then(([p, a]) => { setPlans(p); setAssessments(a); }).catch(e => { if (!controller.signal.aborted) setError(e.message); }).finally(() => { if (!controller.signal.aborted) setLoading(false); });
    return () => controller.abort();
  }, [base, organization, visible, refresh]);
  function reset() { setEditing(null); setActivities([]); setDirty(false); setError(''); setNotice(''); setShowForm(false); setRefresh(n => n + 1); }
  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setError(''); setNotice('');
    const fields = Object.fromEntries(new FormData(event.currentTarget));
    const start = String(fields.start_date), end = String(fields.end_date);
    if (end < start || activities.some(a => a.date < start || a.date > end)) { setError('plan_dates_invalid'); return; }
    if (fields.status === 'planned' && !activities.length) { setError('plan_schedule_required'); return; }
    setBusy(true);
    try {
      await request<Plan>(`${base}${editing ? `/${editing.id}` : ''}`, { method: editing ? 'PUT' : 'POST', body: JSON.stringify({ ...fields, assessment_id: fields.assessment_id ? Number(fields.assessment_id) : null, activities, ...(editing ? { revision: editing.revision } : {}) }) });
      reset(); setNotice('Planejamento salvo.');
    } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  return <><div className="page-title"><div><h1>{t('Planejamento do programa')}</h1><p>{t('Defina o que o programa quer alcançar, quem deve participar e como acompanhar os resultados.')}</p></div></div>
    {error && <p role="alert" className="error">{t(error)}</p>}{notice && <p role="status">{t(notice)}</p>}
    {!showForm && <button className="primary" onClick={() => { setShowForm(true); setNotice(''); }}>{t('Novo planejamento')}</button>}
    {showForm && <section className="action-form"><h2>{t(editing ? 'Editar planejamento' : 'Novo planejamento')}</h2>
      <form key={`${editing?.id ?? 'new'}-${refresh}`} onSubmit={save} onChange={() => setDirty(true)}><fieldset disabled={busy}>
        <label>{t('Nome do programa')}<input name="title" required maxLength={200} defaultValue={editing?.title ?? ''} /></label>
        <label>{t('Avaliação de referência')}<select name="assessment_id" defaultValue={editing?.assessment_id ?? ''}><option value="">{t('Sem vínculo com avaliação')}</option>{assessments.map(a => <option key={a.id} value={a.id}>{t('Avaliação')} #{a.id} · {a.title}</option>)}</select></label>
        {textFields.map(([name, label]) => <label key={name}>{t(label)}<textarea name={name} required maxLength={4000} defaultValue={editing?.[name] ?? ''} /></label>)}
        <label>{t('Responsável pelo programa')}<input name="responsible" required maxLength={200} defaultValue={editing?.responsible ?? ''} /></label>
        <div className="action-fields"><label>{t('Início do programa')}<input type="date" name="start_date" required defaultValue={editing?.start_date ?? ''} /></label><label>{t('Fim do programa')}<input type="date" name="end_date" required defaultValue={editing?.end_date ?? ''} /></label>
          <label>{t('Status do planejamento')}<select name="status" defaultValue={editing?.status ?? 'draft'}>{Object.entries(statusLabels).map(([value, label]) => <option key={value} value={value}>{t(label)}</option>)}</select></label></div>
        <h3>{t('Cronograma de atividades')}</h3><p>{t('Inclua datas dentro do período do programa. Indicadores e metas são definidos pela empresa; não há medição automática nesta etapa.')}</p>
        {activities.map((activity, index) => <fieldset key={index} className="schedule-activity"><legend>{t('Atividade')} {index + 1}</legend><div className="action-fields">
          {(Object.keys(activityLabels) as (keyof Activity)[]).map(key => <label key={key}>{t(activityLabels[key])}<input type={key === 'date' ? 'date' : 'text'} required maxLength={200} value={activity[key]} onChange={e => { const value = e.target.value; setActivities(rows => rows.map((row, i) => i === index ? { ...row, [key]: value } : row)); }} /></label>)}
        </div><button type="button" onClick={() => { setActivities(rows => rows.filter((_, i) => i !== index)); setDirty(true); }}>{t('Remover atividade')}</button></fieldset>)}
        <button type="button" disabled={activities.length >= 100} onClick={() => { setActivities(rows => [...rows, { title: '', theme: '', date: '', responsible: '', indicator: '', target: '' }]); setDirty(true); }}>{t('Adicionar atividade')}</button>
        <div className="action-buttons"><button className="primary">{t(busy ? 'Salvando…' : 'Salvar planejamento')}</button><button type="button" onClick={reset}>{t('Descartar alterações')}</button></div>
      </fieldset></form>
    </section>}
    <h2>{t('Planos do programa')}</h2>{loading && <p role="status">{t('Carregando…')}</p>}
    {!loading && !plans.length && <p>{t('Nenhum planejamento cadastrado.')}</p>}
    <div className="diagnostic-items">{plans.map(plan => <article key={plan.id}><h2>{plan.title}</h2><p>{t(statusLabels[plan.status])} · {plan.start_date} — {plan.end_date} · {plan.responsible}</p>
      <dl>{textFields.map(([name, label]) => <div key={name}><dt>{t(label)}</dt><dd className="saved-evidence">{plan[name]}</dd></div>)}</dl>
      {plan.assessment_id && <p>{t('Avaliação de referência')} #{plan.assessment_id}</p>}
      <h3>{t('Cronograma de atividades')}</h3><ol>{plan.activities.map((a, i) => <li key={i}><strong>{a.date} · {a.title}</strong><p>{a.theme} · {a.responsible}</p><p>{t('Indicador')}: {a.indicator} · {t('Meta')}: {a.target}</p></li>)}</ol>
      <button disabled={dirty || busy || loading} onClick={() => { setShowForm(true); setEditing(plan); setActivities(plan.activities.map(a => ({ ...a }))); setError(''); setNotice(''); window.scrollTo(0, 0); }}>{t('Editar planejamento')}</button>
    </article>)}</div>
  </>;
}
