import { expect, it, vi, afterEach } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { I18n } from '../../i18n';
import { EvolutionCharts, type TrendPoint } from './EvolutionCharts';
afterEach(()=>vi.unstubAllGlobals());
const baseline:TrendPoint={entry_id:null,at:null,result:{domains:[{id:1,name:'Governança',score:'1'},{id:2,name:'Pessoas e Cultura',score:'2'},{id:3,name:'Gestão Técnica',score:'3'},{id:4,name:'Métricas e Indicadores',score:'4'}]}};
it('shows one actual observation per domain without inventing a trend',()=>{
 vi.stubGlobal('localStorage',{getItem:()=> 'pt-BR'});
 const html=renderToStaticMarkup(<I18n><EvolutionCharts points={[baseline]}/></I18n>);
 expect(html).not.toContain('<polyline');
 expect(html.match(/<circle/g)).toHaveLength(4);
 expect(html).toContain('há apenas a avaliação inicial');
});
it('plots recorded observations, including regression, in English',()=>{
 vi.stubGlobal('localStorage',{getItem:()=> 'en'});
 const next:TrendPoint={entry_id:12,at:'2026-10-09T12:00:00Z',result:{domains:baseline.result.domains.map(d=>({...d,score:d.id===1?'0.5':d.score}))}};
 const html=renderToStaticMarkup(<I18n><EvolutionCharts points={[baseline,next]}/></I18n>);
 expect(html.match(/<polyline/g)).toHaveLength(4);
 expect(html).toContain('Since the initial assessment');
 expect(html).toContain('-0.5');
 expect(html).toContain('View values and dates');
 expect(html).toContain('R1');
});
