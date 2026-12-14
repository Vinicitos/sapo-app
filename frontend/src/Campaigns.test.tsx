import { afterEach, expect, it, vi } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { Campaigns } from './Campaigns';
import { TopBar } from './App';
import { I18n } from './i18n';
afterEach(()=>vi.unstubAllGlobals());
it.each(['pt-BR','en'])('provides a four-column template and import-first campaign page in %s',language=>{
 vi.stubGlobal('localStorage',{getItem:()=>language});
 const html=renderToStaticMarkup(<I18n><Campaigns organization={1} onDirty={()=>{}}/></I18n>);
 expect(html).toContain(`/api/v1/organizations/1/awareness/participants/template?language=${language}`);
 expect(html).toContain('accept=".csv,text/csv"');
 expect(html).toContain(language==='en'?'Download spreadsheet template':'Baixar modelo da planilha');
 const nav=renderToStaticMarkup(<I18n><TopBar page="campaigns" authenticated dirty={false} ready logout={()=>{}}/></I18n>);
 expect(nav.indexOf('href="#campanhas"')).toBeGreaterThan(nav.indexOf('href="#avaliacao"'));
 expect(nav.indexOf('href="#campanhas"')).toBeLessThan(nav.indexOf('href="#biblioteca"'));
 expect(nav).toContain('id="maturity-subnavigation" hidden=""');
});
