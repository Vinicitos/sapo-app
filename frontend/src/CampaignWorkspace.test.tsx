import { afterEach, expect, it, vi } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { CampaignBars, CampaignLines, CampaignResults, RecordList, campaignPage, campaignDetail, applyBulkResults, trendSegments, type CampaignRecord } from './CampaignWorkspace';
import { I18n } from './i18n';
import { TopBar } from './App';

const metric=(rate:number|null)=>({count:rate===null?0:1,measured:rate===null?0:2,rate});
const record=(id:number,rate:number|null,status='completed')=>({id,date:`2026-12-0${id}`,title:`Campaign ${id}`,kind:'phishing',status,participants:[{employee_id:1,sent:true}],metrics:{participants:1,sent:1,opened:metric(null),clicked:metric(rate),reported:metric(rate===null?null:100-rate),completed:metric(null)}} as CampaignRecord);
afterEach(()=>vi.unstubAllGlobals());

it.each(['pt-BR','en'])('shows phishing events and completion-only training results in %s',language=>{
 vi.stubGlobal('localStorage',{getItem:()=>language});
 const props={people:[{id:1,name:'Ana Martins',email:'ana@example.test',department:'TI',active:true}],date:'2026-12-01',title:'Example'};
 const phishing=renderToStaticMarkup(<I18n><CampaignResults {...props} kind="phishing" participants={[{employee_id:1,sent:true,qr_scanned:true}]}/></I18n>);
 for(const text of language==='en'?['Recipients','Delivered','QR code scanned','Replied','Attachment opened','Macro enabled','Data entered','Bounced','Download results CSV']:['Destinatários','Entregues','QR Code escaneado','Respondidos','Anexo aberto','Macro habilitada','Dados informados','Falha de entrega','Baixar resultados CSV'])expect(phishing).toContain(text);
 expect(phishing).toContain('ana@example.test');
 const training=renderToStaticMarkup(<I18n><CampaignResults {...props} kind="training" participants={[{employee_id:1,completed:true},{employee_id:2,completed:false},{employee_id:3,completed:null}]}/></I18n>);
 expect(training).toContain(language==='en'?'Not completed':'Não concluiu');
 expect(training).toContain(language==='en'?'Completed':'Concluiu');
 expect(training).toContain(language==='en'?'Not measured':'Sem medição');
 expect(training).not.toContain('event-delivered');expect(training).not.toContain('event-qr_scanned');
});

it('validates new bulk events without losing existing evidence',()=>{
 const rows=[{employee_id:1,delivered:true,attachment_opened:true},{employee_id:2,delivered:true,attachment_opened:false}];
 expect(applyBulkResults(rows,'macro_enabled',true).valid).toBe(false);
 expect(applyBulkResults(rows,'replied',true).participants.every(p=>p.replied)).toBe(true);
 expect(applyBulkResults(rows,'bounced',true).valid).toBe(false);
 expect(applyBulkResults([{employee_id:1,delivered:true,qr_scanned:true}],'data_submitted',true).valid).toBe(true);
});

it('keeps missing rates as gaps rather than zero or connected lines',()=>{
 const records=[record(1,0),record(2,null),record(3,100)];
 expect(trendSegments(records,'clicked')).toEqual([[{index:0,rate:0}],[{index:2,rate:100}]]);
 expect(campaignPage('#campanhas/risco')).toBe('risco');
 expect(campaignPage('#campanhas/unknown')).toBe('visao-geral');
});
it.each(['pt-BR','en'])('renders nullable charts, accessible data and contextual navigation in %s',language=>{
 vi.stubGlobal('localStorage',{getItem:()=>language});vi.stubGlobal('window',{location:{hash:'#campanhas/phishing'}});
 const charts=renderToStaticMarkup(<I18n><CampaignBars kind="phishing" records={[record(1,50),record(2,100,'planned')]}/><CampaignLines kind="phishing" records={[record(1,50)]}/></I18n>);
 expect(charts).toContain(language==='en'?'Not measured':'Sem medição');
 expect(charts).toContain(language==='en'?'View chart data':'Ver dados do gráfico');
 expect(charts).toContain('aria-haspopup="dialog"');
 expect(charts).toContain('popup-trigger-icon');
 expect(charts).toContain(`aria-label="${language==='en'?'View chart data':'Ver dados do gráfico'}"`);
 expect(charts).not.toContain('Cada ponto representa');
 expect(charts).not.toContain('Each point represents');
 expect(charts).not.toContain('<details');
 expect(charts).toContain('Campaign 1');expect(charts).not.toContain('Campaign 2');
 const nav=renderToStaticMarkup(<I18n><TopBar page="campaigns" authenticated dirty={false} ready campaignReady logout={()=>{}}/></I18n>);
 expect(nav).toContain('href="#campanhas/cronograma"');
 expect(nav).toContain('href="#campanhas/phishing" class="active" aria-current="page"');
 const library=renderToStaticMarkup(<I18n><TopBar page="library" authenticated dirty={false} ready campaignReady logout={()=>{}}/></I18n>);
 expect(library).not.toContain('href="#campanhas/cronograma"');
});


it('applies values only to enrolled participants and preserves known exceptions when requested',()=>{
 const rows=[{employee_id:1,sent:true,clicked:null},{employee_id:2,sent:true,clicked:false},{employee_id:3,sent:true,clicked:true}];
 const result=applyBulkResults(rows,'clicked',false,true);
 expect(result.valid).toBe(true);expect(result.changed).toBe(1);
 expect(result.participants.map(p=>p.clicked)).toEqual([false,false,true]);
 expect(rows[0].clicked).toBeNull();
 expect(applyBulkResults(rows,'reported',null).changed).toBe(0);
 expect(applyBulkResults(rows,'reported',false).participants.map(p=>p.reported)).toEqual([false,false,false]);
});
it('rejects invalid bulk events atomically without erasing delivery or submission evidence',()=>{
 const rows=[{employee_id:1,sent:true,clicked:true,data_submitted:true},{employee_id:2,sent:true,clicked:false}];
 const noDelivery=applyBulkResults(rows,'sent',false);
 expect(noDelivery.valid).toBe(false);expect(noDelivery.participants).toBe(rows);
 const noClick=applyBulkResults(rows,'clicked',null);
 expect(noClick.valid).toBe(false);expect(noClick.changed).toBe(0);
 expect(applyBulkResults([{employee_id:1}],'opened',true).valid).toBe(false);
 expect(applyBulkResults([{employee_id:1,completed:null},{employee_id:2,completed:false}],'completed',true).participants.map(p=>p.completed)).toEqual([true,true]);
});
it('recognizes dedicated new and existing campaign URLs without accepting malformed identifiers',()=>{
 expect(campaignDetail('#campanhas/phishing/42')).toEqual({page:'phishing',id:'42'});
 expect(campaignDetail('#campanhas/treinamento/nova')).toEqual({page:'treinamento',id:'nova'});
 for(const hash of ['#campanhas/phishing/0','#campanhas/phishing/-1','#campanhas/phishing/42/other','#campanhas/risco/1'])expect(campaignDetail(hash)).toBeNull();
});

it.each(['pt-BR','en'])('identifies both campaign types with icons and labels in cards and list in %s',language=>{
 for(const view of ['cards','list']){
  vi.stubGlobal('localStorage',{getItem:(key:string)=>key==='sapo-language'?language:key==='sapo-view-campaigns'?view:null});
  const html=renderToStaticMarkup(<I18n><RecordList records={[record(1,50),{...record(2,50),kind:'training'}]} edit={()=>{}}/></I18n>);
  expect(html).toContain('type-phishing');expect(html).toContain('type-training');
  expect(html).toContain('Phishing');expect(html).toContain(language==='en'?'Training':'Treinamento');
  expect(html.match(/aria-hidden="true"/g)).toHaveLength(2);
  expect(html.includes('<table>')).toBe(view==='list');
 }
});
