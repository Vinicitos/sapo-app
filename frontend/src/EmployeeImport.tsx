import { useEffect, useRef, useState } from 'react';
import { request } from './api';
import { useI18n } from './i18n';

type Preview = { digest: string; total: number; valid: number; rows: { line: number; name: string; email: string; department: string; active: boolean; errors: string[] }[] };
export function EmployeeImport({ organization, blocked, onDirty, onImported }: { organization: number; blocked: boolean; onDirty: (value: boolean) => void; onImported: () => void }) {
  const { t, language } = useI18n();
  const [content, setContent] = useState(''), [preview, setPreview] = useState<Preview | null>(null);
  const [busy, setBusy] = useState(false), [error, setError] = useState(''), [imported, setImported] = useState<number | null>(null);
  const [fileKey, setFileKey] = useState(0);
  const generation = useRef(0);
  useEffect(() => onDirty(!!content || busy), [content, busy, onDirty]);
  const base = `/organizations/${organization}/employees/import`;
  function change(value: string) { generation.current++; setContent(value); setPreview(null); setError(''); setImported(null); }
  async function read(file?: File) {
    change(''); const version = generation.current;
    if (!file) return;
    if (file.size > 1_000_000) { setError('csv_too_large'); return; }
    setBusy(true);
    try { const value = new TextDecoder('utf-8', { fatal: true }).decode(await file.arrayBuffer()); if (generation.current === version) setContent(value); }
    catch { if (generation.current === version) setError('csv_encoding_invalid'); }
    finally { setBusy(false); }
  }
  async function validate() {
    setBusy(true); setError(''); setImported(null); setPreview(null);
    try { setPreview(await request<Preview>(`${base}/preview`, { method: 'POST', body: JSON.stringify({ content }) })); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  async function save() {
    if (!preview || preview.valid !== preview.total || blocked || busy) return;
    setBusy(true); setError('');
    try { const result = await request<{ imported: number }>(base, { method: 'POST', body: JSON.stringify({ content, digest: preview.digest }) }); change(''); setFileKey(n => n + 1); setImported(result.imported); onImported(); }
    catch (e) { setError((e as Error).message); setPreview(null); } finally { setBusy(false); }
  }
  return <section className="action-form"><h2>{t('Importar colaboradores')}</h2>
    <p>{t('CSV UTF-8, até 1 MB e 1.000 colaboradores. Colunas: nome, email, setor e ativo (opcional). Use vírgula ou ponto e vírgula. Cadastre os setores antes de importar.')}</p>
    <p>{t('A importação adiciona colaboradores; não altera registros existentes nem cria contas de login. Corrija todos os erros antes de confirmar.')}</p>
    <a href={`data:text/csv;charset=utf-8,${encodeURIComponent(language === 'en' ? 'name,email,department,active\n' : 'nome,email,setor,ativo\n')}`} download="sapo-colaboradores.csv">{t('Baixar modelo CSV')}</a>
    {error && <p className="error" role="alert">{t(error)}</p>}{imported !== null && <p role="status">{imported} {t(imported === 1 ? 'colaborador importado.' : 'colaboradores importados.')}</p>}
    <fieldset disabled={busy || blocked}><label>{t('Arquivo CSV')}<input key={fileKey} type="file" accept=".csv,text/csv" onChange={e => void read(e.target.files?.[0])} /></label>
      <label>{t('Conteúdo CSV')}<textarea rows={6} value={content} maxLength={1_000_000} onChange={e => change(e.target.value)} /></label>
      <div className="action-buttons"><button disabled={!content} onClick={() => void validate()}>{t('Validar e visualizar')}</button><button onClick={() => { change(''); setFileKey(n => n + 1); }}>{t('Limpar importação')}</button></div>
    </fieldset>
    {preview && <><h3>{t('Prévia da importação')}</h3><p>{preview.valid} / {preview.total} {t('linhas válidas')}</p>
      <div className="policy-table csv-preview"><table><thead><tr>{['Linha', 'Nome', 'E-mail', 'Setor', 'Ativo', 'Validação'].map(label => <th key={label} scope="col">{t(label)}</th>)}</tr></thead><tbody>{preview.rows.map(row => <tr key={row.line}><td>{row.line}</td><td>{row.name}</td><td>{row.email}</td><td>{row.department}</td><td>{t(row.active ? 'Sim' : 'Não')}</td><td>{row.errors.length ? row.errors.map(t).join(' · ') : t('Pronto para importar')}</td></tr>)}</tbody></table></div>
      <button className="primary" disabled={busy || blocked || preview.valid !== preview.total} onClick={() => void save()}>{t('Confirmar importação')}</button>
    </>}
  </section>;
}
