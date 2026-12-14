import type { Participant } from './CampaignWorkspace';

export type CampaignSheet = {kind:string;title:string;date:string;end_date:string|null;responsible:string;status:string;completed_date:string|null;theme:string;evidence:string;participants:Participant[]};
export type SheetPerson = {id:number;name:string;email?:string;department:string;active:boolean};
export type SheetEvent = {key:keyof Participant;label:string};
export const campaignFields = [
 ['title','Título'],['date','Data'],['end_date','Data final'],['responsible','Responsável'],
 ['status','Status'],['completed_date','Data de conclusão'],['theme','Tema'],['evidence','Evidência'],
] as const;
export const campaignStatusLabels:Record<string,string>={planned:'Planejada',in_progress:'Em andamento',blocked:'Bloqueada',completed:'Concluída',archived:'Arquivada'};

export function makeCampaignCsv(draft:CampaignSheet,people:SheetPerson[],events:SheetEvent[],t:(s:string)=>string) {
 const cell=(value:string)=>`"${(/^[=+\-@\t\r]/.test(value)?"'":"")+value.replace(/"/g,'""')}"`;
 const rows:string[][]=[['SAPO',draft.kind,'1'],[t('Campo'),t('Valor'),t('Orientações')]];
 for(const [key,label] of campaignFields){
  const hint=key==='status'?Object.values(campaignStatusLabels).map(t).join(' | '):key.includes('date')?t('DD/MM/AAAA ou AAAA-MM-DD'):key==='title'?t('Obrigatório'):'';
  rows.push([t(label),key==='status'?t(campaignStatusLabels[draft.status]):draft[key]??'',hint]);
 }
 rows.push([],[t('Participantes e medições'),t(draft.kind==='training'?'Use Concluiu ou Não concluiu; vazio significa Sem medição. Remova quem não participa.':'Use Sim ou Não; vazio significa Sem medição. Remova quem não participa.')],[t('E-mail'),t('Nome'),t('Setor'),...events.map(e=>t(e.label))]);
 for(const person of people.filter(p=>p.active||draft.participants.some(row=>row.employee_id===p.id))){
  const participant=draft.participants.find(row=>row.employee_id===person.id);
  rows.push([person.email??'',person.name,person.department,...events.map(({key})=>{
   const value=participant?.[key];return value==null?'':t(key==='completed'?(value?'Concluiu':'Não concluiu'):value?'Sim':'Não');
  })]);
 }
 return '\uFEFF'+rows.map(row=>row.map(cell).join(';')).join('\r\n')+'\r\n';
}
