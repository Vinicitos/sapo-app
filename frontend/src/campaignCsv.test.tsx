import { afterEach, expect, it, vi } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { makeCampaignCsv, type CampaignSheet } from './campaignCsv';
import { CampaignSpreadsheet } from './CampaignSpreadsheet';
import { I18n } from './i18n';
import { english } from './translations';

afterEach(()=>vi.unstubAllGlobals());
const people=[{id:1,name:'Ana; Martins',email:'ana@example.test',department:'TI',active:true},{id:2,name:'Bruno',email:'bruno@example.test',department:'RH',active:false}];
const draft:CampaignSheet={kind:'training',title:'=Literal title',date:'2026-12-08',end_date:null,responsible:'Ana',status:'completed',completed_date:null,theme:'Credentials',evidence:'Two\nlines with "quotes"',participants:[{employee_id:1,completed:false}]};
it.each(['pt-BR','en'])('exports metadata once, active people and explicit completion values in %s',language=>{
 vi.stubGlobal('localStorage',{getItem:()=>language});
 const t=(value:string)=>language==='en'?english[value]??value:value;
 const csv=makeCampaignCsv(draft,people,[{key:'completed',label:'Concluiu'}],t);
 expect(csv.startsWith('\ufeff"SAPO";"training";"1"')).toBe(true);
 expect(csv).toContain('"\'=Literal title"');
 expect(csv).toContain('Two\nlines with ""quotes""');
 expect(csv).toContain('"Ana; Martins"');expect(csv).not.toContain('bruno@example.test');
 expect(csv).toContain(language==='en'?'Not completed':'Não concluiu');
 expect(csv).not.toContain('Entregues');
 const retained=makeCampaignCsv({...draft,participants:[...draft.participants,{employee_id:2,completed:null}]},people,[{key:'completed',label:'Concluiu'}],t);
 expect(retained).toContain('bruno@example.test');
 const html=renderToStaticMarkup(<I18n><CampaignSpreadsheet draft={draft} people={people} events={[{key:'completed',label:'Concluiu'}]} base="/unused" onApply={()=>{}} onBusy={()=>{}}/></I18n>);
 expect(html).toContain('type="file"');expect(html).toContain('accept=".csv,text/csv"');
});
