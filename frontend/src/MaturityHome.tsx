import { Popup } from './Popup';
import { useEffect, useState } from 'react';
import { request, assessmentPath, type Assessment, type Summary } from './api';
import { useI18n } from './i18n';
import { TopBar, type Identity } from './App';
import { AssessmentEditor } from './modules/maturity/AssessmentEditor';
import { ActionJourney } from './modules/maturity/ActionJourney';
import { Results } from './modules/maturity/Results';
import { CampaignWorkspace } from './CampaignWorkspace';
import { FrameworkLibrary } from './modules/framework-library/FrameworkLibrary';

export const hasAnswers = (assessment: Summary | null) => !!assessment && assessment.total > 0 && assessment.answered === assessment.total;
export function maturityPage(hash: string, ready: boolean) {
 const path = hash.split('/')[0];
 if (path === '#campanhas') return ready ? 'campaigns' : 'assessment';
 if (path === '#biblioteca') return 'library';
 if (path === '#avaliacao') return 'assessment';
 if (path === '#plano-acao') return ready ? 'actions' : 'assessment';
 if (path === '#evolucao') return ready ? 'evolution' : 'assessment';
 if (path === '' || path === '#inicio' || path === '#resultados') return ready ? 'home' : 'assessment';
 return 'assessment';
}
const domainNames = ['Governança','Pessoas e Cultura','Gestão Técnica','Métricas e Indicadores'];

export function AssessmentWelcome({ company, busy, start }: {company:string; busy:boolean; start:()=>void}) {
 const { t } = useI18n();
 return <><div className="page-title"><div><p className="eyebrow">{company} / {t('PONTO DE PARTIDA')}</p><h1>{t('Antes de evoluir,')}<br/><span>{t('entenda onde está.')}</span></h1><p>{t('Avalie a maturidade do seu programa de conscientização em Segurança da Informação.')}</p></div></div>
 <div className="bento-grid welcome-grid"><section className="bento-card hero-card"><span className="tile-label">01 / {t('AVALIAÇÃO DE MATURIDADE')}</span><h2>{t('Seu programa começa com um diagnóstico.')}</h2><p>{t('Responda às perguntas sobre as práticas da empresa. Ao finalizar, consulte os resultados por domínio na visão geral.')}</p><button className="lime-button" disabled={busy} onClick={start}>{t(busy ? 'Carregando…' : 'Iniciar avaliação')} <span aria-hidden="true">↗</span></button></section>
 <section className="bento-card count-card"><span className="tile-label">{t('O QUE VAMOS AVALIAR')}</span><strong className="giant-number">73<span>{t('perguntas')}</span></strong><p>{t('Quatro domínios. Uma visão do seu programa.')}</p><div className="mini-blocks" aria-hidden="true"><i/><i/><i/><i/></div></section>
 {domainNames.map((name,i) => <section className="bento-card domain-tile" key={name}><span className="tile-number">0{i+1}</span><h2>{t(name)}</h2></section>)}
 <section className="bento-card library-tile"><div><span className="tile-label">{t('CONSULTE ENQUANTO RESPONDE')}</span><h2>{t('O framework, sempre por perto.')}</h2><p>{t('Entenda os conceitos e as orientações do SAPO na biblioteca.')}</p></div><a className="outline-link" href="#biblioteca">{t('Abrir biblioteca')} <span aria-hidden="true">↗</span></a></section></div></>;
}

export function AnswerOverview({ assessment, onComplete }: {assessment:Assessment; onComplete:()=>void}) {
 const { t } = useI18n();
 const complete = assessment.domains.flatMap(d => d.questions).filter(q => ['Sim','Completo'].includes(q.value ?? '')).length;
 return <><div className="page-title"><div><p className="eyebrow">{t('SEU DIAGNÓSTICO')} / {t('MATURIDADE')}</p><h1>{t('Resultados')}</h1></div><a className="outline-link" href="#avaliacao">{t('Consultar respostas')} ↗</a></div>
 <Results organization={assessment.organization_id} base={assessmentPath(assessment.organization_id,assessment.id)} revision={assessment.revision} status={assessment.status} onComplete={onComplete}/><Popup title={t('Detalhes das respostas')}><div className="bento-grid result-grid"><section className="bento-card hero-card"><span className="tile-label">{t('QUESTIONÁRIO RESPONDIDO')}</span><h2>{t('O primeiro passo está feito.')}</h2><p>{t('As respostas formam o diagnóstico inicial da empresa. A pontuação de maturidade usa os critérios de cálculo revisados por você abaixo.')}</p><div className="answered-stamp"><strong>{assessment.answered}/{assessment.total}</strong><span>{t('respostas salvas')}</span></div></section>
 <section className="bento-card count-card"><span className="tile-label">{t('PRÁTICAS DECLARADAS COMPLETAS')}</span><strong className="giant-number">{complete}<span>{t('de')} {assessment.total}</span></strong><p>{t('Respostas Sim ou Completo. Esta contagem não é a nota de maturidade.')}</p></section>
 {assessment.domains.map((d,i) => {const full=d.questions.filter(q => ['Sim','Completo'].includes(q.value ?? '')).length;return <section className="bento-card domain-tile" key={d.id}><span className="tile-number">0{i+1}</span><h2>{t(d.name)}</h2><strong className="domain-stat">{full}<small> / {d.questions.length}</small></strong><p>{t('práticas declaradas completas')}</p><progress value={full} max={d.questions.length} aria-label={`${t(d.name)}: ${full}/${d.questions.length}`}/></section>;})}
 </div></Popup></>;
}

export function MaturityWorkspace({identity, logout, accessError}: {identity:Identity; logout:()=>void; accessError:string}) {
 const { t } = useI18n();
 const [assessment,setAssessment]=useState<Assessment|null>(null);
 const [loading,setLoading]=useState(true);
 const [starting,setStarting]=useState(false);
 const [error,setError]=useState('');
 const [dirty,setDirty]=useState(false);
 const [taskDirty,setTaskDirty]=useState(false);
 const [campaignDirty,setCampaignDirty]=useState(false);
 const [campaignReady,setCampaignReady]=useState(false);
 const [hash,setHash]=useState(window.location.hash);
 const [refresh,setRefresh]=useState(0);
 const ready=hasAnswers(assessment) && !dirty;
 const requestedPage=maturityPage(hash,ready);
 const page=taskDirty && requestedPage==='home' ? 'actions' : requestedPage;
 useEffect(() => {const changed=()=>{setHash(window.location.hash);window.scrollTo(0,0);};window.addEventListener('hashchange',changed);return()=>window.removeEventListener('hashchange',changed);},[]);
 useEffect(() => {
  const controller=new AbortController();setLoading(true);setError('');
  request<Summary[]>(assessmentPath(identity.organization_id),{signal:controller.signal}).then(async rows => {
   const next=rows[0] ? await request<Assessment>(assessmentPath(identity.organization_id,rows[0].id),{signal:controller.signal}) : null;
   if (!controller.signal.aborted) setAssessment(next);
  }).catch(e=>{if (!controller.signal.aborted)setError(e.message);}).finally(()=>{if(!controller.signal.aborted)setLoading(false);});
  return()=>controller.abort();
 },[identity.organization_id,refresh]);
 async function start(){setStarting(true);setError('');try{setAssessment(await request<Assessment>('/maturity/start',{method:'POST'}));window.location.hash='avaliacao';}catch(e){setError((e as Error).message);}finally{setStarting(false);}}
 function showResult(next:Assessment){setAssessment(next);setDirty(false);window.location.hash='resultados';window.scrollTo(0,0);}
 return <div className="app-shell signed-in"><a className="skip-link" href="#main-content" onClick={e=>{e.preventDefault();document.getElementById('main-content')?.focus();}}>{t('Ir para o conteúdo')}</a><TopBar page={page} authenticated dirty={dirty||taskDirty||campaignDirty} ready={ready} campaignReady={campaignReady} logout={logout}/><main id="main-content" tabIndex={-1}>
 <div className="workspace-bar"><span>{identity.company}</span><span>{identity.name}</span></div>
 {(dirty||taskDirty||campaignDirty) && <p className="draft-notice" role="status">{t('Há alterações não salvas. Retorne ao formulário para salvar ou descartar antes de sair.')}</p>}
 {(error||accessError) && <p className="error" role="alert">{t(error||accessError)} <button disabled={dirty||taskDirty||campaignDirty} onClick={()=>setRefresh(n=>n+1)}>{t('Tentar novamente')}</button></p>}
 {loading ? <p role="status">{t('Carregando…')}</p> : <><div hidden={page!=='assessment'}>{assessment ? <AssessmentEditor key={assessment.id} initial={assessment} onDirty={setDirty} onSaved={setAssessment} onClose={showResult}/> : <AssessmentWelcome company={identity.company} busy={starting} start={start}/>}</div>
 {ready && assessment && page==='home' && <AnswerOverview assessment={assessment} onComplete={()=>setRefresh(n=>n+1)}/>}
 {ready && assessment && <div hidden={page!=='actions' && page!=='evolution'}><ActionJourney assessment={assessment} mode={page==='evolution'?'evolution':'actions'} onDirty={setTaskDirty}/></div>}
 {hasAnswers(assessment)&&<div hidden={page!=='campaigns'}><CampaignWorkspace organization={identity.organization_id} onDirty={setCampaignDirty} onReady={setCampaignReady}/></div>}
 <div hidden={page!=='library'}><FrameworkLibrary/></div></>}
 <footer>SAPO · Security Awareness Program Open-source</footer></main></div>;
}
