import { useStoredState } from '../../useStoredState';
import { Modal } from '../../Modal';
import { useI18n } from '../../i18n';
import { questionsEnglish } from '../../questions-en';
import { useEffect, useState } from 'react';
import { assessmentPath, request, type Assessment, type Progress } from '../../api';

export function buildProgress(data: Assessment): Progress {
  return { revision: data.revision,
    answers: data.domains.flatMap(d => d.questions.map(q => ({ question_id: q.id, value: q.value, evidence: q.value ? q.evidence : null }))),
    notes: data.domains.map(d => ({ domain_id: d.id, text: d.note })) };
}

export function AssessmentEditor({ initial, onClose, onDirty, onSaved }: { initial: Assessment; onClose: (data: Assessment) => void; onDirty?: (dirty: boolean) => void; onSaved?: (data: Assessment) => void }) {
  const { t, language } = useI18n();
  const [data, setData] = useState(initial);
  const [savedDomain, setDomainIndex] = useStoredState(`sapo-domain-${initial.organization_id}-${initial.id}`,0);
  const domainIndex=Number.isInteger(savedDomain)&&savedDomain>=0&&savedDomain<data.domains.length?savedDomain:0;
  const [reviewing,setReviewing]=useState(false);
  const [evidenceQuestion,setEvidenceQuestion]=useState<number|null>(null);
  const [evidenceDraft,setEvidenceDraft]=useState('');
  const selectedQuestion=data.domains.flatMap(d=>d.questions).find(q=>q.id===evidenceQuestion);
  const [dirty, setDirty] = useState(false);
  const evidenceChanged=!!selectedQuestion&&evidenceDraft!==(selectedQuestion.evidence??'');
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');
  useEffect(() => { onDirty?.(dirty||evidenceChanged); }, [dirty, evidenceChanged, onDirty]);
  const domain = data.domains[domainIndex];
  const locked = !['draft', 'in_progress'].includes(data.status);
  const answered = data.domains.reduce((n, d) => n + d.questions.filter(q => q.value !== null).length, 0);
  const path = assessmentPath(data.organization_id, data.id);
  useEffect(() => { window.scrollTo({ top: 0, behavior: 'auto' }); }, [domainIndex]);

  useEffect(() => {
    const guard = (event: BeforeUnloadEvent) => { if (dirty||evidenceChanged) { event.preventDefault(); event.returnValue = ''; } };
    window.addEventListener('beforeunload', guard);
    return () => window.removeEventListener('beforeunload', guard);
  }, [dirty,evidenceChanged]);

  function editQuestion(id: number, changes: { value?: string | null; evidence?: string }) {
    setData(current => ({ ...current, domains: current.domains.map(d => ({ ...d, questions: d.questions.map(q => q.id === id ? { ...q, ...changes, ...(changes.value === null ? { evidence: null } : {}) } : q) })) }));
    setDirty(true); setMessage(''); setError('');
  }

  async function operation(action: 'save' | 'reload' | 'submit') {
    setBusy(true); setError(''); setMessage('');
    try {
      const next = action === 'reload' ? await request<Assessment>(path) : await request<Assessment>(`${path}/${action === 'save' ? 'progress' : 'submit'}`, {
        method: action === 'save' ? 'PUT' : 'POST', body: JSON.stringify(action === 'save' ? buildProgress(data) : { revision: data.revision }),
      });
      setReviewing(false); setData(next); setDirty(false); onSaved?.(next);
      if (action === 'submit') onClose(next);
      setMessage(action === 'save' ? 'Progresso salvo no banco.' : action === 'submit' ? 'Avaliação enviada para revisão. Respostas preservadas.' : 'Dados salvos recarregados.');
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  return <div className="assessment-editor">
    <div className="page-title"><div><p className="eyebrow">{t('Avaliação')} #{data.id}</p><h1>{t(data.title)}</h1><p>{t('Avalie as práticas do programa de conscientização da sua empresa.')}</p></div><button className="secondary" onClick={() => onClose(data)} disabled={busy || dirty || answered !== data.total}>{t('Visão geral')}</button></div>
    <section className="progress-panel"><div><strong>{answered} {t('de')} {data.total} {t('perguntas respondidas')}</strong><span>{locked ? t(data.status === 'completed' ? 'Avaliação concluída' : 'Enviada para revisão') : dirty ? t('Alterações ainda não salvas') : t('Dados salvos')}</span></div><progress value={answered} max={data.total || 1} aria-label={t('perguntas respondidas')} /><p className="caption">{t('Preenchimento não é pontuação de maturidade. As quatro observações são opcionais.')}</p></section>
    <div className="assessment-workspace"><nav className="domain-nav" aria-label={t('Domínios do Assessment')}>{data.domains.map((d, i) => <button key={d.id} className={i === domainIndex ? 'domain active' : 'domain'} onClick={() => setDomainIndex(i)} aria-current={i === domainIndex ? 'step' : undefined}><strong>{t(d.name)}</strong><span>{d.questions.filter(q => q.value !== null).length}/{d.questions.length} {t('respondidas')}</span></button>)}</nav>
    <section className="question-panel"><div className="domain-heading"><span className="eyebrow">{t('DOMÍNIO')} {domainIndex + 1} {t('DE')} {data.domains.length}</span><h2>{t(domain.name)}</h2></div>
      {domain.questions.map(q => <fieldset className="question" key={q.id} disabled={busy}>
        <legend><span className="question-code">{q.code}</span>{language === 'en' ? questionsEnglish[q.code]?.text ?? q.text : q.text}</legend>
        {q.description && <p className="description">{language === 'en' ? questionsEnglish[q.code]?.description ?? q.description : q.description}</p>}
        <div className="options">{q.response_options.map(option => <label className={q.value === option ? 'option selected' : 'option'} key={option}><input type="radio" disabled={locked} name={`question-${q.id}`} value={option} checked={q.value === option} onChange={() => editQuestion(q.id, { value: option })} />{t(option)}</label>)}
          {q.value !== null && <button type="button" className="text-button" disabled={locked} onClick={() => editQuestion(q.id, { value: null })}>{t('Limpar resposta')}</button>}
        </div>
        <button type="button" className="text-button" disabled={busy||q.value===null} onClick={()=>{setEvidenceQuestion(q.id);setEvidenceDraft(q.evidence??'');}}>{t(q.evidence?'Consultar evidência':'Adicionar evidência')}</button>{q.evidence&&<p className="question-evidence-preview">{q.evidence}</p>}

      </fieldset>)}
      <div className="notes"><label htmlFor="domain-note">{t('Observações de')} {t(domain.name)}</label><textarea id="domain-note" rows={4} maxLength={4000} value={domain.note} disabled={busy || locked} onChange={e => { setData(current => ({ ...current, domains: current.domains.map(d => d.id === domain.id ? { ...d, note: e.target.value } : d) })); setDirty(true); setMessage(''); }} /></div>
      <div className="domain-paging"><button className="secondary" disabled={domainIndex === 0} onClick={() => setDomainIndex(i => i - 1)}>{t('Domínio anterior')}</button><button className="secondary" disabled={domainIndex === data.domains.length - 1} onClick={() => setDomainIndex(i => i + 1)}>{t('Próximo domínio')}</button></div>
    </section></div>
    {reviewing&&<Modal title={t('Revisar envio da avaliação')} onClose={()=>setReviewing(false)} busy={busy}><p>{t('Ao enviar, as respostas iniciais serão bloqueadas para edição. As próximas mudanças serão registradas na Evolução, preservando o diagnóstico inicial.')}</p><ul>{data.domains.map(d=><li key={d.id}>{t(d.name)}: {d.questions.filter(q=>q.value!==null).length}/{d.questions.length}</li>)}</ul><p>{t('Confira respostas e evidências antes de confirmar. Os critérios de cálculo serão revisados na próxima etapa.')}</p>{error&&<p className="error" role="alert">{t(error)}</p>}<div className="modal-actions"><button className="primary" disabled={busy} onClick={()=>void operation('submit')}>{t('Confirmar envio e bloquear respostas')}</button></div></Modal>}
    {selectedQuestion&&<Modal title={`${t('Evidência ou justificativa (opcional)')} · ${selectedQuestion.code}`} onClose={()=>setEvidenceQuestion(null)} dirty={evidenceDraft!==(selectedQuestion.evidence??'')}><h3>{language==='en'?questionsEnglish[selectedQuestion.code]?.text??selectedQuestion.text:selectedQuestion.text}</h3><label>{t('Evidência ou justificativa (opcional)')}<textarea readOnly={locked} rows={6} maxLength={4000} value={evidenceDraft} onChange={e=>setEvidenceDraft(e.target.value)}/></label><div className="modal-actions">{!locked&&<button className="primary" onClick={()=>{editQuestion(selectedQuestion.id,{evidence:evidenceDraft});setEvidenceQuestion(null);}}>{t('Usar evidência')}</button>}</div></Modal>}
    <div className="assessment-actions"><div className="assessment-actions-inner"><div aria-live="polite" className="assessment-feedback">{error ? <p role="alert" className="error">{t(error)} {t('Suas alterações continuam nesta tela.')}</p> : <p>{busy ? t('Salvando…') : message ? t(message) : dirty ? t('Alterações ainda não salvas') : ''}</p>}</div>
      <div className="save-actions"><button className="secondary" disabled={busy} onClick={() => {if(!dirty||window.confirm(t('Descartar alterações não salvas?')))void operation('reload');}}>{dirty ? t('Descartar alterações e recarregar') : t('Recarregar')}</button>
      {!locked && <><button className="primary" disabled={busy || !dirty} onClick={() => operation('save')}>{t('Salvar progresso')}</button><button className="secondary" disabled={busy || dirty || answered !== data.total || !data.total} onClick={() => setReviewing(true)}>{t('Revisar e enviar avaliação')}</button></>}</div>
    </div></div>
  </div>;
}
