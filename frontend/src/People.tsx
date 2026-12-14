import { useEffect, useState, type FormEvent } from 'react';
import { request } from './api';
import { useI18n } from './i18n';
import { EmployeeImport } from './EmployeeImport';
type Department = { id: number; name: string };
type Employee = { id: number; name: string; email: string; department_id: number; active: boolean; revision: number };
export function People({ organization, onDirty }: { organization: number; onDirty: (value: boolean) => void }) {
  const { t } = useI18n();
  const [departments, setDepartments] = useState<Department[]>([]);
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [editing, setEditing] = useState<Employee | null>(null);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(true);
  const [refresh, setRefresh] = useState(0);
  const [filter, setFilter] = useState('');
  const [employeeDirty, setEmployeeDirty] = useState(false);
  const [departmentDirty, setDepartmentDirty] = useState(false);
  const [importDirty, setImportDirty] = useState(false);
  const [editingDepartment, setEditingDepartment] = useState<Department | null>(null);
  const dirty = employeeDirty || departmentDirty || importDirty;
  const base = `/organizations/${organization}`;
  useEffect(() => { onDirty(dirty); const guard = (e: BeforeUnloadEvent) => { if (dirty) e.preventDefault(); }; window.addEventListener('beforeunload', guard); return () => window.removeEventListener('beforeunload', guard); }, [dirty, onDirty]);
  useEffect(() => { const controller = new AbortController(); setBusy(true);
    Promise.all([request<Department[]>(`${base}/departments`, { signal: controller.signal }), request<Employee[]>(`${base}/employees`, { signal: controller.signal })]).then(([d, e]) => { setDepartments(d); setEmployees(e); }).catch(e => { if (!controller.signal.aborted) setError(e.message); }).finally(() => { if (!controller.signal.aborted) setBusy(false); });
    return () => controller.abort();
  }, [base, refresh]);
  async function save(event: FormEvent<HTMLFormElement>, department: boolean) {
    event.preventDefault(); setBusy(true); setError(''); const form = event.currentTarget; const fields = new FormData(form);
    const payload = department ? { name: fields.get('name'), ...(editingDepartment ? { previous_name: editingDepartment.name } : {}) } : { name: fields.get('name'), email: fields.get('email'), department_id: Number(fields.get('department_id')), active: fields.get('active') === 'on', ...(editing ? { revision: editing.revision } : {}) };
    try { await request(`${base}/${department ? `departments${editingDepartment ? `/${editingDepartment.id}` : ''}` : `employees${editing ? `/${editing.id}` : ''}`}`, { method: (department ? editingDepartment : editing) ? 'PUT' : 'POST', body: JSON.stringify(payload) }); form.reset(); if (department) { setEditingDepartment(null); setDepartmentDirty(false); } else { setEditing(null); setEmployeeDirty(false); } setRefresh(n => n + 1); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  return <><div className="page-title"><div><h1>{t('Pessoas e setores')}</h1><p>{t('Organize o time da empresa. O cadastro de colaboradores não cria contas de acesso.')}</p></div></div>
    {error && <p role="alert" className="error">{t(error)}</p>}
    <EmployeeImport organization={organization} blocked={employeeDirty || departmentDirty || busy} onDirty={setImportDirty} onImported={() => setRefresh(n => n + 1)} />
    <section className="action-form"><h2>{t('Setores')}</h2><div className="action-buttons">{departments.map(d => <button key={d.id} disabled={busy || dirty} onClick={() => setEditingDepartment(d)}>{d.name} · {t('Editar setor')}</button>)}</div><form key={`${editingDepartment?.id ?? 'new-department'}-${refresh}`} onSubmit={e => save(e, true)} onChange={() => setDepartmentDirty(true)}><label>{t('Nome do setor')}<input name="name" required maxLength={200} disabled={employeeDirty} defaultValue={editingDepartment?.name ?? ''} /></label><button disabled={busy || employeeDirty}>{t(editingDepartment ? 'Salvar setor' : 'Adicionar setor')}</button><button type="button" disabled={busy || employeeDirty} onClick={() => { setEditingDepartment(null); setDepartmentDirty(false); setRefresh(n => n + 1); }}>{t('Cancelar edição')}</button>{editingDepartment && <button type="button" disabled={busy || dirty} onClick={async () => { setBusy(true); setError(''); try { await request(`${base}/departments/${editingDepartment.id}`, { method: 'DELETE' }); setEditingDepartment(null); setRefresh(n => n + 1); } catch (e) { setError((e as Error).message); } finally { setBusy(false); } }}>{t('Excluir setor vazio')}</button>}</form></section>
    <section className="action-form"><h2>{t(editing ? 'Editar colaborador' : 'Adicionar colaborador')}</h2><form key={`${editing ? `${editing.id}-${editing.revision}` : 'new'}-${refresh}`} onSubmit={e => save(e, false)} onChange={() => setEmployeeDirty(true)}>
      <fieldset disabled={busy || departmentDirty}><label>{t('Nome')}<input name="name" defaultValue={editing?.name ?? ''} required maxLength={200} /></label><label>{t('E-mail')}<input type="email" name="email" defaultValue={editing?.email ?? ''} required maxLength={254} /></label>
      <label>{t('Setor')}<select name="department_id" required defaultValue={editing?.department_id ?? ''}><option value="" disabled>{t('Selecione um setor')}</option>{departments.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}</select></label>
      <label className="review-confirm"><input type="checkbox" name="active" defaultChecked={editing?.active ?? true} />{t('Colaborador ativo')}</label><div className="action-buttons"><button className="primary" disabled={busy || !departments.length}>{t('Salvar colaborador')}</button><button type="button" disabled={busy} onClick={() => { setEditing(null); setEmployeeDirty(false); setRefresh(n => n + 1); }}>{t('Cancelar edição')}</button></div></fieldset>
    </form></section>
    <label>{t('Buscar colaboradores')}<input value={filter} onChange={e => setFilter(e.target.value)} /></label>
    <div className="diagnostic-items">{employees.filter(e => `${e.name} ${e.email}`.toLocaleLowerCase().includes(filter.toLocaleLowerCase())).map(e => <article key={e.id}><h2>{e.name}</h2><p>{e.email} · {departments.find(d => d.id === e.department_id)?.name} · {t(e.active ? 'Ativo' : 'Inativo')}</p><button disabled={busy || dirty} onClick={() => setEditing(e)}>{t('Editar colaborador')}</button></article>)}</div>
    {!employees.length && !busy && <p>{t('Nenhum colaborador cadastrado.')}</p>}
  </>;
}
