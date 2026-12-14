import { useEffect, useId, useRef, type ReactNode } from 'react';
import { useI18n } from './i18n';

export function Modal({ title, children, onClose, busy = false, dirty = false }: {
  title: string; children: ReactNode; onClose: () => void; busy?: boolean; dirty?: boolean;
}) {
  const dialog = useRef<HTMLDialogElement>(null);
  const titleId = useId();
  const { t } = useI18n();
  useEffect(() => {
    const element = dialog.current!;
    let shown=false;
    let overflow='';
    function sync(){
      const visible=!element.closest('[hidden]');
      if(visible&&!shown){overflow=document.body.style.overflow;element.showModal();document.body.style.overflow='hidden';shown=true;}
      else if(!visible&&shown){element.close();document.body.style.overflow=overflow;shown=false;}
    }
    sync();
    const observer=new MutationObserver(sync);
    observer.observe(document.getElementById('root')??document.body,{subtree:true,attributes:true,attributeFilter:['hidden']});
    return()=>{observer.disconnect();element.close();if(shown)document.body.style.overflow=overflow;};
  }, []);
  function close() {
    if (!busy && (!dirty || window.confirm(t('Descartar alterações não salvas?')))) onClose();
  }
  return <dialog ref={dialog} className="app-modal" aria-labelledby={titleId}
    onCancel={event => { event.preventDefault(); close(); }}
    onClick={event => { if (event.target === event.currentTarget) {
      const rect = event.currentTarget.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) close();
    } }}>
    <header className="modal-heading"><h2 id={titleId}>{title}</h2><button type="button" disabled={busy} onClick={close} aria-label={t('Fechar janela')}>×</button></header>
    {busy && <p className="modal-saving" role="status">{t('Salvando…')}</p>}
    <div className="modal-content" inert={busy}>{children}</div>
  </dialog>;
}
