import { useState } from 'react';
import { useI18n } from './i18n';

export type View = 'cards' | 'list';
export function useView(key: string) {
  const [view, setView] = useState<View>(() => {
    try { return localStorage.getItem(`sapo-view-${key}`) === 'list' ? 'list' : 'cards'; }
    catch { return 'cards'; }
  });
  return [view, (next: View) => {
    setView(next);
    try { localStorage.setItem(`sapo-view-${key}`, next); } catch { /* Storage may be unavailable. */ }
  }] as const;
}
export function ViewToggle({ view, onChange }: { view: View; onChange: (view: View) => void }) {
  const { t } = useI18n();
  return <div className="view-toggle" role="group" aria-label={t('Visualização')}>
    <button type="button" aria-pressed={view === 'cards'} onClick={() => onChange('cards')}>{t('Cartões')}</button>
    <button type="button" aria-pressed={view === 'list'} onClick={() => onChange('list')}>{t('Lista')}</button>
  </div>;
}
