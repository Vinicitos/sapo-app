import { useEffect, useRef, useState } from 'react';
import { request } from './api';
import { useI18n } from './i18n';
import { campaignFields, campaignStatusLabels, makeCampaignCsv, type CampaignSheet, type SheetEvent, type SheetPerson } from './campaignCsv';
import type { Participant } from './CampaignWorkspace';

type Preview = {valid:boolean;errors:{row:number;field:string;code:string}[];data:CampaignSheet|null;participants:(SheetPerson & Participant)[]};

export function CampaignSpreadsheet({draft,people,events,base,onApply,onBusy}:{draft:CampaignSheet;people:SheetPerson[];events:SheetEvent[];base:string;onApply:(data:CampaignSheet)=>void;onBusy:(busy:boolean)=>void}) {
 const {t}=useI18n();
 const [preview,setPreview]=useState<Preview|null>(null),[error,setError]=useState(''),[busy,setBusy]=useState(false);
 const fileInput=useRef<HTMLInputElement>(null);
 const generation=useRef(0);
 useEffect(()=>()=>{generation.current++;onBusy(false);},[onBusy]);
 function download(){
  const url=URL.createObjectURL(new Blob([makeCampaignCsv(draft,people,events,t)],{type:'text/csv;charset=utf-8'}));
  const link=document.createElement('a');link.href=url;link.download=`sapo-${draft.kind}-modelo.csv`;document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
 }
 async function read(file:File){
  const attempt=++generation.current;setError('');setPreview(null);
  if(file.size>1_048_576){setError('campaign_sheet_size');return;}
  setBusy(true);onBusy(true);
  try{
   let content:string;
   try{content=new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer());}catch{throw new Error('csv_encoding_invalid');}
   const result=await request<Preview>(base+'/preview',{method:'POST',body:JSON.stringify({kind:draft.kind,content})});
   if(attempt===generation.current)setPreview(result);
  }catch(e){if(attempt===generation.current)setError((e as Error).message);}
  finally{if(attempt===generation.current){setBusy(false);onBusy(false);}}
 }
 const fieldLabel=(field:string)=>campaignFields.find(([key])=>key===field)?.[1]??events.find(e=>e.key===field)?.label??({email:'E-mail',participants:'Participantes e medições'} as Record<string,string>)[field]??field;
 return <section className="campaign-spreadsheet" aria-label={t('Preencher por planilha')}>
  <div><h3>{t('Preencher por planilha')}</h3><p>{t('Baixe o CSV com as pessoas cadastradas, preencha no Excel ou LibreOffice e importe para conferir antes de salvar.')}</p></div>
  <div className="campaign-sheet-actions"><button type="button" disabled={busy} onClick={download}>{t(draft.kind==='phishing'?'Baixar modelo de phishing':'Baixar modelo de treinamento')}</button><button type="button" disabled={busy} onClick={()=>fileInput.current?.click()}>{t(busy?'Validando…':'Importar planilha preenchida')}</button><input ref={fileInput} type="file" accept=".csv,text/csv" hidden onChange={e=>{const file=e.target.files?.[0];e.target.value='';if(file)void read(file);}}/></div>
  {error&&<p className="error" role="alert">{t(error)}</p>}
  {preview&&<div className="campaign-sheet-preview"><h3>{t('Prévia da planilha')}</h3>{preview.errors.length>0?<><p role="alert" className="error">{t('Corrija os erros na planilha e importe novamente.')}</p><ul className="campaign-sheet-errors">{preview.errors.map((issue,i)=><li key={i}>{t('Linha')} {issue.row}{issue.field&&` · ${t(fieldLabel(issue.field))}`}: {t(issue.code)}</li>)}</ul></>:<>
   <dl className="campaign-sheet-fields">{campaignFields.map(([key,label])=><div key={key}><dt>{t(label)}</dt><dd>{key==='status'?t(campaignStatusLabels[preview.data?.status??'planned']):preview.data?.[key]||'—'}</dd></div>)}</dl>
   <p>{preview.participants.length} {t('participantes na planilha')}</p><div className="policy-table campaign-sheet-table"><table><thead><tr><th>{t('Nome')}</th><th>{t('E-mail')}</th><th>{t('Setor')}</th>{events.map(event=><th key={event.key}>{t(event.label)}</th>)}</tr></thead><tbody>{preview.participants.map(person=><tr key={person.id}><td>{person.name}</td><td>{person.email}</td><td>{person.department}</td>{events.map(({key})=><td key={key}>{person[key]==null?t('Sem medição'):t(key==='completed'?(person[key]?'Concluiu':'Não concluiu'):person[key]?'Sim':'Não')}</td>)}</tr>)}</tbody></table></div>
   <p>{t('Aplicar substituirá os campos e os participantes do rascunho. O banco só será alterado ao salvar a campanha.')}</p><button type="button" className="primary" onClick={()=>{if(preview.data){onApply(preview.data);setPreview(null);}}}>{t('Aplicar ao rascunho')}</button>
  </>}<button type="button" onClick={()=>setPreview(null)}>{t('Fechar prévia')}</button></div>}
 </section>;
}
