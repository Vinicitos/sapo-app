import { Modal } from './Modal';
import { useStoredState } from './useStoredState';
import { useEffect, useState } from 'react';
import { request } from './api';
import { useI18n } from './i18n';

type Person = {id:number;name:string;email:string;joined_on:string|null;department:string;active:boolean;department_id:number;revision:number};
type Preview = {digest:string;total:number;valid:number;new_departments:string[];rows:{line:number;name:string;email:string;joined_on:string;department:string;errors:string[]}[]};
export function Campaigns({organization,onDirty,onImported,onUpdated}:{organization:number;onDirty:(value:boolean)=>void;onImported?:()=>void;onUpdated?:()=>void}) {
 const {t,language}=useI18n();
 const [editing,setEditing]=useState<Person|null>(null);const [changed,setChanged]=useState(false);const [departments,setDepartments]=useState<{id:number;name:string}[]>([]);
 const [query,setQuery]=useStoredState(`sapo-people-search-${organization}`,'');
 const [people,setPeople]=useState<Person[]>([]),[preview,setPreview]=useState<Preview|null>(null);
 const [content,setContent]=useState(''),[busy,setBusy]=useState(false),[error,setError]=useState('');
 const [fileName,setFileName]=useState(''),[fileKey,setFileKey]=useState(0),[notice,setNotice]=useState('');
 const base=`/organizations/${organization}/awareness/participants`;
 useEffect(()=>{const controller=new AbortController();request<Person[]>(base,{signal:controller.signal}).then(setPeople).catch(e=>{if(!controller.signal.aborted)setError(e.message);});return()=>controller.abort();},[base]);
 useEffect(()=>{onDirty(!!content||busy||changed);},[content,busy,changed,onDirty]);
 useEffect(()=>{const warn=(e:BeforeUnloadEvent)=>{if(content||busy||changed){e.preventDefault();e.returnValue='';}};window.addEventListener('beforeunload',warn);return()=>window.removeEventListener('beforeunload',warn);},[content,busy,changed]);
 function clear(resetFile=true){setContent('');setPreview(null);setFileName('');setError('');setNotice('');if(resetFile)setFileKey(n=>n+1);}
 async function read(file?:File){
  clear(false);if(!file)return;
  if(!file.name.toLowerCase().endsWith('.csv')){setError('participants_file_invalid');return;}
  if(file.size>1_000_000){setError('csv_too_large');return;}
  setBusy(true);setFileName(file.name);
  try{const value=new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer());if(!value.trim()){setError('csv_empty');return;}setContent(value);setPreview(await request<Preview>(base+'/preview',{method:'POST',body:JSON.stringify({content:value})}));}
  catch(e){setError(e instanceof TypeError?'csv_encoding_invalid':(e as Error).message);}
  finally{setBusy(false);}
 }
 async function save(){
  if(!preview||preview.valid!==preview.total||busy)return;
  setBusy(true);setError('');
  try{const result=await request<{imported:number}>(base+'/import',{method:'POST',body:JSON.stringify({content,digest:preview.digest})});clear();setNotice(`${result.imported} ${t(result.imported===1?'colaborador importado.':'colaboradores importados.')}`);setPeople(await request<Person[]>(base));onImported?.();}
  catch(e){setError((e as Error).message);setPreview(null);}
  finally{setBusy(false);}
 }
 async function edit(person:Person){setError('');try{setDepartments(await request<{id:number;name:string}[]>(base+'/departments'));setChanged(false);setEditing({...person});}catch(e){setError((e as Error).message);}}
 async function update(){if(!editing)return;setBusy(true);setError('');try{await request(`${base}/${editing.id}`,{method:'PUT',body:JSON.stringify(editing)});setEditing(null);setChanged(false);setPeople(await request<Person[]>(base));onUpdated?.();setNotice(t('Participante atualizado.'));}catch(e){setError((e as Error).message);}finally{setBusy(false);}}
 const displayDate=(value:string|null)=>value?new Date(value+'T12:00:00').toLocaleDateString(language):t('Não informado');
 return <><div className="page-title"><div><p className="eyebrow">{t('DO DIAGNÓSTICO À PRÁTICA')}</p><h1>{t('Campanhas de conscientização')}</h1><p>{t('Comece definindo quem fará parte do programa.')}</p></div></div>
 <section className="campaign-import-intro"><div><p className="eyebrow">{t('PRIMEIRO PASSO')}</p><h2>{t('Importe seus colaboradores.')}</h2><p>{t('Baixe o modelo, preencha os dados e confira a prévia antes de confirmar.')}</p></div><a className="lime-button" href={`/api/v1${base}/template?language=${language}`} download={language==='en'?'sapo-participants-template.csv':'sapo-modelo-colaboradores.csv'}>{t('Baixar modelo da planilha')} ↓</a></section>
 <section className="bento-card campaign-import"><h2>{t('Preparar a lista de participantes')}</h2><p>{t('Preencha nome, e-mail, data de entrada na empresa e setor. Use CSV UTF-8, até 1 MB e 1.000 colaboradores. Datas: DD/MM/AAAA ou AAAA-MM-DD.')}</p><p>{t('Setores novos serão criados somente na confirmação. Colaboradores existentes não serão alterados e nenhuma conta de acesso será criada.')}</p>
 {error&&<p className="error" role="alert">{t(error)}</p>}{notice&&<p className="import-success" role="status">{notice}</p>}
 <fieldset disabled={busy}><label>{t('Selecionar planilha CSV')}<input key={fileKey} type="file" accept=".csv,text/csv" onChange={e=>void read(e.target.files?.[0])}/></label>{fileName&&<p>{fileName}</p>}{busy&&<p role="status">{t('Carregando…')}</p>}{content&&<button type="button" onClick={()=>clear()}>{t('Descartar importação')}</button>}</fieldset>
 {preview&&<div className="campaign-preview"><h3>{t('Confira antes de importar')}</h3><p>{preview.valid} / {preview.total} {t('linhas válidas')}</p>{preview.new_departments.length>0&&<p><strong>{t('Setores que serão criados')}:</strong> {preview.new_departments.join(', ')}</p>}{preview.valid!==preview.total&&<p className="error">{t('Corrija as linhas indicadas na planilha e selecione o arquivo novamente.')}</p>}
 <div className="policy-table"><table><thead><tr>{['Linha','Nome','E-mail','Data de entrada','Setor','Validação'].map(label=><th scope="col" key={label}>{t(label)}</th>)}</tr></thead><tbody>{preview.rows.map(row=><tr key={row.line}><td>{row.line}</td><td>{row.name}</td><td>{row.email}</td><td>{row.errors.includes('participants_date_invalid')?row.joined_on:displayDate(row.joined_on)}</td><td>{row.department}</td><td>{row.errors.length?row.errors.map(t).join(' · '):t('Pronto para importar')}</td></tr>)}</tbody></table></div><button className="primary" disabled={busy||preview.valid!==preview.total} onClick={()=>void save()}>{t('Confirmar importação')}</button></div>}
 </section><section className="bento-card campaign-people"><h2>{t('Colaboradores cadastrados')} <span className="people-count">{people.length}</span></h2><label>{t('Buscar participante')}<input type="search" value={query} onChange={e=>setQuery(e.target.value)}/></label>{!people.length?<p>{t('Sua lista ainda está vazia. Importe a primeira planilha para começar.')}</p>:<div className="policy-table"><table><thead><tr>{['Nome','E-mail','Data de entrada','Setor','Ativo','Ações'].map(label=><th key={label} scope="col">{t(label)}</th>)}</tr></thead><tbody>{people.filter(p=>`${p.name} ${p.email} ${p.department}`.toLocaleLowerCase().includes(query.toLocaleLowerCase())).map(person=><tr key={person.id}><td>{person.name}</td><td>{person.email}</td><td>{displayDate(person.joined_on)}</td><td>{person.department}</td><td>{t(person.active?'Sim':'Não')}</td><td><button disabled={busy} onClick={()=>void edit(person)}>{t('Editar')}</button></td></tr>)}</tbody></table></div>}</section>{editing&&<Modal title={t('Editar participante')} onClose={()=>{setEditing(null);setChanged(false);}} busy={busy} dirty={changed}><form onSubmit={e=>{e.preventDefault();void update();}} onChange={()=>setChanged(true)}>{error&&<p className="error" role="alert">{t(error)}</p>}<label>{t('Nome')}<input required maxLength={200} value={editing.name} onChange={e=>setEditing({...editing,name:e.target.value})}/></label><label>{t('E-mail')}<input required type="email" maxLength={254} value={editing.email} onChange={e=>setEditing({...editing,email:e.target.value})}/></label><label>{t('Setor')}<select value={editing.department_id} onChange={e=>setEditing({...editing,department_id:Number(e.target.value)})}>{departments.map(d=><option key={d.id} value={d.id}>{d.name}</option>)}</select></label><label>{t('Data de entrada')}<input type="date" value={editing.joined_on??''} onChange={e=>setEditing({...editing,joined_on:e.target.value||null})}/></label><label className="selection-check"><input type="checkbox" checked={editing.active} onChange={e=>setEditing({...editing,active:e.target.checked})}/>{t('Ativo')}</label><p>{t('Alterações no cadastro não reescrevem o histórico das campanhas.')}</p><div className="modal-actions"><button className="primary" disabled={busy}>{t('Salvar participante')}</button></div></form></Modal>}</>;
}
