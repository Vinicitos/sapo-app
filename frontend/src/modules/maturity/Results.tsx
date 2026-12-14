import { useEffect, useState, type FormEvent } from 'react';
import { Modal } from '../../Modal';
import { RadarChart } from './RadarChart';
import { request } from '../../api';
import { useI18n } from '../../i18n';

type Rules = { domains: { id: number; name: string; maximum: number; band_limits: number[] }[]; overall_method?: string };
type Policy = { id: number; version: string; hash: string; rules: Rules };
type Proposal = { hash: string; rules: Rules };
type SavedResult = { completed_at:string; hash: string; policy: Policy; result: { domains: { id: number; name: string; numerator: number; maximum: number; score: string; band: string }[]; overall: { score: string } | null } };
const bands: Record<string, string> = { incomplete: 'Incompleto', partial: 'Parcial', median: 'Mediano', majority: 'Majoritariamente', complete: 'Completo' };


function CriteriaTable({ rules }: { rules: Rules }) {
  const { t } = useI18n();
  return <div className="policy-table"><table><thead><tr><th>{t('Domínio')}</th>{Object.values(bands).map(b => <th key={b}>{t(b)}</th>)}</tr></thead><tbody>{rules.domains.map(d => <tr key={d.id}><th>{t(d.name)}</th>{d.band_limits.map((limit, i) => <td key={i}>{i === 0 ? 0 : d.band_limits[i - 1] + 1}–{limit}</td>)}</tr>)}</tbody></table></div>;
}

export function Results({ organization, base, revision, status, onComplete }: { organization: number; base: string; revision: number; status: string; onComplete: () => void }) {
  const { t, language } = useI18n();
  const [policies, setPolicies] = useState<Policy[]>([]);
  const [saved, setSaved] = useState<SavedResult | null>(null);
  const [proposal, setProposal] = useState<Proposal | null>(null);
  const [selected, setSelected] = useState('');
  const [busy, setBusy] = useState(true);
  const [error, setError] = useState('');
  const [criteria, setCriteria] = useState(false);
  const [evolution,setEvolution]=useState<{current:SavedResult['result']|null;entries:{created_at:string}[]}|null>(null);
  const [showCurrent,setShowCurrent]=useState(false);
  const policyPath = `/organizations/${organization}/maturity-policy`;
  useEffect(() => {
    const controller = new AbortController(); setBusy(true); setError('');
    Promise.all([request<Policy[]>(policyPath, { signal: controller.signal }), request<SavedResult | null>(`${base}/result`, { signal: controller.signal }),request<{current:SavedResult['result']|null;entries:{created_at:string}[]}>(`${base}/evolution`,{signal:controller.signal})])
      .then(([p, r, e]) => { if(!controller.signal.aborted){setPolicies(p); setSaved(r);setEvolution(e);} })
      .catch(e => { if (!controller.signal.aborted) setError(e.message); })
      .finally(() => { if (!controller.signal.aborted) setBusy(false); });
    return () => controller.abort();
  }, [policyPath, base, revision]);
  async function review() {
    setBusy(true); setError('');
    try { setProposal(await request<Proposal>(`${policyPath}/proposal`)); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  async function approve(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); if (!proposal) return; setBusy(true); setError('');
    const fields = new FormData(event.currentTarget);
    try {
      const policy = await request<Policy>(policyPath, { method: 'POST', body: JSON.stringify({ proposal_hash: proposal.hash, overall_method: fields.get('overall_method'), reviewed_and_applicable: fields.get('reviewed') === 'on' }) });
      setPolicies(await request<Policy[]>(policyPath)); setSelected(String(policy.id)); setProposal(null);
    } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  async function complete() {
    setBusy(true); setError('');
    try { setSaved(await request<SavedResult>(`${base}/complete`, { method: 'POST', body: JSON.stringify({ revision, policy_id: Number(selected) }) })); onComplete(); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  const score = (value: string) => new Intl.NumberFormat(language === 'en' ? 'en' : 'pt-BR', { maximumFractionDigits: 2 }).format(Number(value));
  const displayed=showCurrent&&evolution?.current?evolution.current:saved?.result;
  return <section className="maturity-results"><h2>{t('Resultado de maturidade')}</h2>
    {error && <p role="alert" className="error">{t(error)}</p>}
    {busy && <p role="status">{t('Carregando…')}</p>}
    {saved&&displayed ? <><div className="section-toolbar"><div><h3>{t(showCurrent?'Situação atual':'Avaliação inicial')}</h3><p>{new Date(showCurrent&&evolution?.entries.length?evolution.entries.at(-1)!.created_at:saved.completed_at).toLocaleString(language)}</p></div>{!!evolution?.entries.length&&<div className="view-toggle" role="group" aria-label={t('Resultado apresentado')}><button aria-pressed={!showCurrent} onClick={()=>setShowCurrent(false)}>{t('Inicial')}</button><button aria-pressed={showCurrent} onClick={()=>setShowCurrent(true)}>{t('Atual')}</button></div>}</div>
      
      {displayed.overall && <p className="overall-score"><strong>{score(displayed.overall.score)} / 5</strong> · {t('Resultado geral')}</p>}
      <div className="radar-layout"><RadarChart domains={displayed.domains}/><div className="diagnostic-summary pillar-cards">{displayed.domains.map(d => <article key={d.id}><h3>{t(d.name)}</h3><strong className="domain-score">{score(d.score)} / 5</strong><p>{t(bands[d.band])}</p><p className="caption">{d.numerator} / {d.maximum} {t('pontos')}</p></article>)}</div></div>
      <button onClick={()=>setCriteria(true)}>{t('Consultar critérios')}</button>{criteria&&<Modal title={t('Critérios de cálculo')} onClose={()=>setCriteria(false)}><p>{t('Agregação')}: {t(saved.policy.rules.overall_method === 'by_points' ? 'Proporção dos pontos' : saved.policy.rules.overall_method === 'equal_domains' ? 'Mesmo peso por domínio' : 'Somente por domínio')}</p><CriteriaTable rules={saved.policy.rules} /></Modal>}
    </> : !busy&&<>
      <p>{t('Revise e aprove uma política local antes de concluir. A proposta não é uma metodologia oficial publicada.')}</p>
      <button disabled={busy} onClick={review}>{t('Revisar critérios de cálculo')}</button>
      {proposal && <Modal title={t('Critérios para esta empresa')} onClose={()=>setProposal(null)} busy={busy}><form className="policy-review" onSubmit={approve}>
        {error&&<p role="alert" className="error">{t(error)}</p>}
        <p>{t('Escala principal: Não = 0, Parcial = 1, Mediano = 2, Majoritariamente = 3, Completo = 4. Subperguntas: Não = 0, Sim = 1. A soma de cada domínio é normalizada de 0 a 5.')}</p>
        <p>{t('A proposta corrige limites sobrepostos, inclui 18 em Mediano na Governança e usa máximo 28 em Métricas. Respostas ausentes impedem a conclusão. Não aplicável não possui regra de cálculo.')}</p>
        <CriteriaTable rules={proposal.rules} />
        <label>{t('Agregação')}<select name="overall_method" defaultValue="" required><option value="" disabled>{t('Selecione os critérios')}</option><option value="none">{t('Somente por domínio')}</option><option value="equal_domains">{t('Mesmo peso por domínio')}</option><option value="by_points">{t('Proporção dos pontos')}</option></select></label>
        <p className="caption">{t('Mesmo peso: média dos quatro resultados normalizados. Proporção: soma dos pontos dividida pela soma dos máximos, vezes 5. Não há classificação geral por faixa.')}</p>
        <label className="review-confirm"><input type="checkbox" name="reviewed" required />{t('Revisei os critérios e confirmo que todas as perguntas são aplicáveis à empresa.')}</label>
        <div className="action-buttons"><button className="primary" disabled={busy}>{t('Aprovar política local')}</button><button type="button" disabled={busy} onClick={() => setProposal(null)}>{t('Cancelar edição')}</button></div>
      </form></Modal>}
      {!!policies.length && <div className="result-completion"><label>{t('Política aprovada')}<select value={selected} onChange={e => setSelected(e.target.value)}><option value="">{t('Selecione os critérios')}</option>{policies.map(p => <option key={p.id} value={p.id}>{t('Política')} #{p.id} · {t(p.rules.overall_method === 'by_points' ? 'Proporção dos pontos' : p.rules.overall_method === 'equal_domains' ? 'Mesmo peso por domínio' : 'Somente por domínio')}</option>)}</select></label><button className="primary" disabled={busy || !selected || status !== 'awaiting_review'} onClick={complete}>{t('Concluir e preservar resultado')}</button></div>}
      {status !== 'awaiting_review' && <p className="caption">{t('Responda todas as perguntas e envie a avaliação para revisão antes de concluir.')}</p>}
    </>}
  </section>;
}
