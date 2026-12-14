import { useStoredState } from './useStoredState';
import { afterEach, expect, it, vi } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { I18n } from './i18n';
import { Modal } from './Modal';
import { ViewToggle, useView } from './ViewToggle';

afterEach(() => vi.unstubAllGlobals());
it.each(['pt-BR', 'en'])('labels the dialog and both view choices in %s', language => {
  vi.stubGlobal('localStorage', { getItem: () => language });
  const html = renderToStaticMarkup(<I18n><Modal title="Example" onClose={() => {}} busy><p>Content</p></Modal><ViewToggle view="list" onChange={() => {}}/></I18n>);
  expect(html).toContain('<dialog');
  expect(html).toContain('aria-labelledby=');
  expect(html).toContain(language === 'en' ? 'Close dialog' : 'Fechar janela');
  expect(html).toContain(language === 'en' ? 'Cards' : 'Cartões');
  expect(html).toContain(language === 'en' ? 'List' : 'Lista');
  expect(html).toContain('aria-pressed="true"');
  expect(html).toContain('disabled=""');
});
it('uses the saved list preference and tolerates unavailable storage', () => {
  function Preference() { const [view] = useView('actions'); return <span>{view}</span>; }
  vi.stubGlobal('localStorage', { getItem: () => 'list' });
  expect(renderToStaticMarkup(<Preference/>)).toContain('list');
  vi.stubGlobal('localStorage', { getItem: () => { throw new Error('unavailable'); } });
  expect(renderToStaticMarkup(<Preference/>)).toContain('cards');
});

it('restores persisted filters and rejects malformed or incompatible stored values',()=>{
 function Filter(){const [value]=useStoredState('filter','all');return <span>{value}</span>;}
 vi.stubGlobal('localStorage',{getItem:()=>JSON.stringify('done')});
 expect(renderToStaticMarkup(<Filter/>)).toContain('done');
 for(const value of ['null','{broken','32']){vi.stubGlobal('localStorage',{getItem:()=>value});expect(renderToStaticMarkup(<Filter/>)).toContain('all');}
});
