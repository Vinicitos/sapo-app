import { useI18n } from '../../i18n';
import { useEffect, useState } from 'react';
import { Modal } from '../../Modal';
import Markdown, { defaultUrlTransform } from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { request } from '../../api';
import { localImage, repositoryPath } from './links';

type DocumentEntry = { id: string; title: string; category: string; language: string; source_path: string; source_url: string | null; sha256: string; category_id: string; origin: string; version: string };
type Index = { repository: string; commit: string; license: string; imported_on: string; library_version: string; categories: {id:string;titles:Record<string,string>}[]; documents: DocumentEntry[] };
type Document = DocumentEntry & { markdown: string; commit: string | null };
const fromHash = () => window.location.hash.startsWith('#biblioteca/') ? window.location.hash.slice('#biblioteca/'.length) : 'pt-getting-started';

export function FrameworkLibrary() {
  const { t, language: appLanguage } = useI18n();
  const [index, setIndex] = useState<Index | null>(null);
  const [selected, setSelected] = useState(fromHash);
  const [document, setDocument] = useState<Document | null>(null);
  const language = appLanguage;
  useEffect(() => {
    const id = `${appLanguage === 'en' ? 'en' : 'pt'}-${selected.replace(/^(en|pt)-/, '')}`;
    setSelected(id); setQuery('');
    if (window.location.hash.startsWith('#biblioteca')) window.location.hash = `biblioteca/${id}`;
  }, [appLanguage]);
  const [query, setQuery] = useState('');
  const [expanded, setExpanded] = useState<Record<string,boolean>>({});
  useEffect(()=>{
    const category=index?.documents.find(entry=>entry.id===selected)?.category_id;
    if(category)setExpanded(previous=>({...previous,[category]:true}));
  },[index,selected]);
  useEffect(()=>{
    if(query.trim()&&index)setExpanded(previous=>({...previous,...Object.fromEntries(index.categories.map(category=>[category.id,true]))}));
  },[query,index]);
  const [error, setError] = useState('');
  const [license, setLicense] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const controller = new AbortController();
    request<Index>('/framework-library', { signal: controller.signal }).then(setIndex)
      .catch(e => { if (!controller.signal.aborted) { setError(e.message); setLoading(false); } });
    return () => controller.abort();
  }, []);
  useEffect(() => {
    const changed = () => { if (window.location.hash.startsWith('#biblioteca/')) setSelected(fromHash()); };
    window.addEventListener('hashchange', changed);
    return () => window.removeEventListener('hashchange', changed);
  }, []);
  useEffect(() => {
    if (!index) return;
    const entry = index.documents.find(item => item.id === selected);
    if (!entry) { setDocument(null); setError('Documento não disponível nesta versão local.'); setLoading(false); return; }
    setLoading(true); setError(''); setDocument(null);
    const controller = new AbortController();
    request<Document>(`/framework-library/${entry.id}`, { signal: controller.signal }).then(setDocument)
      .catch(e => { if (!controller.signal.aborted) setError(e.message); })
      .finally(() => { if (!controller.signal.aborted) setLoading(false); });
    return () => controller.abort();
  }, [index, selected]);

  function choose(id: string) {
    setQuery(''); setSelected(id); window.location.hash = `biblioteca/${id}`;
    window.scrollTo({ top: 0, behavior: 'auto' });
  }
  async function showLicense() {
    try { const result = await request<{ text: string }>('/framework-library/license'); setLicense(result.text); }
    catch (e) { setError((e as Error).message); }
  }
  const entries = index?.documents.filter(entry => entry.language === language && `${entry.title} ${t(entry.category)}`.toLocaleLowerCase().includes(query.toLocaleLowerCase())) ?? [];

  return <>
    <div className="page-title"><div><p className="eyebrow">{t('FRAMEWORK SAPO')}</p><h1>{t('Biblioteca do framework')}</h1></div></div>
    <div className="library-workspace"><aside className="library-sidebar"><label htmlFor="library-search">{t('Filtrar documentos')}</label><input id="library-search" value={query} onChange={e => setQuery(e.target.value)} placeholder={t('Título ou categoria')} />
      <nav aria-label={t('Documentos do framework')}>{index?.categories.map(category=>{const rows=entries.filter(e=>e.category_id===category.id);const title=category.titles[language];const matches=!query.trim()||rows.length>0||title.toLocaleLowerCase().includes(query.toLocaleLowerCase());if(!matches)return null;const open=!!expanded[category.id];return <section className="library-category" key={category.id}><h2><button className="library-category-toggle" type="button" aria-expanded={open} aria-controls={`library-category-${category.id}`} onClick={()=>setExpanded(previous=>({...previous,[category.id]:!open}))}><span className="category-chevron" aria-hidden="true">{open?'▾':'▸'}</span><span>{title}</span><span className="category-count">{rows.length}</span></button></h2><div id={`library-category-${category.id}`} className="library-category-links" hidden={!open}>{rows.map(entry=><button key={entry.id} className={entry.id===selected?'domain active':'domain'} aria-current={entry.id===selected?'page':undefined} onClick={()=>choose(entry.id)}><strong>{entry.title}</strong></button>)}{!rows.length&&<p className="library-category-empty">{t('Ainda não há documentos nesta categoria.')}</p>}</div></section>;})}</nav>
      {index && !entries.length && <p>{t('Nenhum documento corresponde ao filtro.')}</p>}
      <button className="text-button" onClick={showLicense}>{t('Ler licença do conteúdo')}</button>
      {license && <Modal title={t('Licença MIT')} onClose={()=>setLicense('')}><pre className="license-text">{license}</pre></Modal>}
    </aside><section className="library-content">
      {loading && <p role="status">{t('Carregando documento…')}</p>}
      {error && <p role="alert" className="error">{t(error)}</p>}
      {document && <><div className="document-meta"><span className="hero-label">{document.language === 'pt-BR' ? 'Português' : 'English'}</span>{document.source_url?<a href={document.source_url} target="_blank" rel="noopener noreferrer">{t('Ver original no GitHub ↗')}</a>:<span>{t('Guia da aplicação')}</span>}</div>
        <article className="markdown-body" lang={document.language} aria-label={document.title}><Markdown remarkPlugins={[remarkGfm]} skipHtml urlTransform={url => defaultUrlTransform(url.replace(/\\/g, '/'))} components={{
          a: ({ href, children }) => {
            const path = repositoryPath(document.source_path, href ?? '');
            const linked = index?.documents.find(item => item.source_path === path);
            if (linked) return <button className="markdown-link" onClick={() => choose(linked.id)}>{children}</button>;
            if (href && /^https?:\/\//i.test(href)) return <a href={href} target="_blank" rel="noopener noreferrer">{children} ↗</a>;
            return <span>{children}</span>;
          },
          img: ({ src, alt }) => { const url=localImage(document.source_path,typeof src==='string'?src:'');return url?<a href={url} target="_blank" rel="noopener noreferrer"><img src={url} alt={alt || t('Ciclo do programa SAPO')} /></a>:<span className="caption">{t('Imagem indisponível na cópia local')}: {alt}</span>; },
        }}>{document.markdown}</Markdown></article>

      </>}
    </section></div>
  </>;
}
