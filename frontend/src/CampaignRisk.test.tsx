import { afterEach, expect, it, vi } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { CampaignRisk, sortRiskRows, type RiskRow } from './CampaignRisk';
import { I18n } from './i18n';
import { Popup } from './Popup';

afterEach(()=>vi.unstubAllGlobals());
const rows:RiskRow[]=[
 {name:'Ágata',department:'Tecnologia',score:20,risk_level:'low'},
 {name:'Bruno',department:'Financeiro',score:80,risk_level:'high'},
 {name:'Carla',department:'Financeiro',score:null,risk_level:null},
 {name:'Daniel',department:'Pessoas',score:40,risk_level:'medium'},
];
it('sorts risk, department and accented names, keeping missing scores last in both directions',()=>{
 expect(sortRiskRows(rows,'name',false,'pt-BR').map(r=>r.name)).toEqual(['Ágata','Bruno','Carla','Daniel']);
 expect(sortRiskRows(rows,'department',false,'pt-BR')[0].name).toBe('Bruno');
 expect(sortRiskRows(rows,'risk_level',true,'pt-BR').map(r=>r.name)).toEqual(['Bruno','Daniel','Ágata','Carla']);
 expect(sortRiskRows(rows,'score',false,'pt-BR').map(r=>r.name)).toEqual(['Ágata','Daniel','Bruno','Carla']);
 expect(rows[0].name).toBe('Ágata');
});
it.each(['pt-BR','en'])('shows classified people and departments with sortable columns, without coverage in %s',language=>{
 vi.stubGlobal('localStorage',{getItem:()=>language});
 const html=renderToStaticMarkup(<I18n><CampaignRisk users={rows} departments={[{name:'Tecnologia',total:1,measured:1,score:20,risk_level:'low'}]} risk={{score:46.7,risk_level:'medium',total:4,measured:3}}/></I18n>);
 for(const level of ['low','medium','high','unknown'])expect(html).toContain(`risk-${level}`);
 expect(html).toContain('aria-sort="descending"');
 expect(html).toContain('program-risk-medium');
 expect(html).toContain('risk-band-card');
 expect(html).toContain(language==='en'?'Departments by risk':'Setores por risco');
 expect(html).not.toContain(language==='en'?'Coverage':'Cobertura');
});
it('opens supplementary content as a dialog rather than an inline disclosure',()=>{
 vi.stubGlobal('localStorage',{getItem:()=> 'pt-BR'});
 const closed=renderToStaticMarkup(<I18n><Popup title="Ver dados">Data</Popup></I18n>);
 expect(closed).toContain('aria-haspopup="dialog"');expect(closed).not.toContain('<details');expect(closed).not.toContain('<dialog');
 const opened=renderToStaticMarkup(<I18n><Popup title="Ver dados" defaultOpen><table><tbody><tr><td>42</td></tr></tbody></table></Popup></I18n>);
 expect(opened).toContain('<dialog');expect(opened).toContain('app-modal');expect(opened).toContain('<td>42</td>');expect(opened).toContain('Fechar janela');
});
