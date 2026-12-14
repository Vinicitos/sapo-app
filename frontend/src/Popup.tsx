import { useState, type ReactNode } from 'react';
import { Modal } from './Modal';

export function Popup({ title, children, defaultOpen = false, busy = false, iconOnly = false }: {
 title: string; children: ReactNode; defaultOpen?: boolean; busy?: boolean; iconOnly?: boolean;
}) {
 const [open, setOpen] = useState(defaultOpen);
 return <div className={`popup-trigger${iconOnly?' popup-trigger-icon':''}`}>
  <button type="button" aria-haspopup="dialog" aria-label={iconOnly?title:undefined} title={iconOnly?title:undefined} onClick={() => setOpen(true)}>{!iconOnly&&title} <span aria-hidden="true">↗</span></button>
  {open && <Modal title={title} busy={busy} onClose={() => setOpen(false)}>{children}</Modal>}
 </div>;
}
