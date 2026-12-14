import { useState } from 'react';
import { useI18n } from './i18n';
import { Popup } from './Popup';
import type { Metric } from './CampaignWorkspace';

export type RiskLevel = 'low' | 'medium' | 'high' | null;
export type RiskRow = {id?:number;name:string;department?:string;score:number|null;risk_level:RiskLevel;total?:number;measured?:number;indicators?:Record<string,Metric>};
export type RiskSummary = {score:number|null;risk_level:RiskLevel;measured:number;total:number};
type SortKey = 'name'|'department'|'score'|'risk_level'|'clicked'|'reported'|'completed'|'total';
const labels = {low:'Baixo',medium:'Médio',high:'Alto'};

export function sortRiskRows(rows:RiskRow[],key:SortKey,descending:boolean,language:string) {
 const value=(row:RiskRow)=>key==='risk_level'?row.score:key in (row.indicators??{})?row.indicators![key].rate:row[key as keyof RiskRow];
 const collator=new Intl.Collator(language,{sensitivity:'base',numeric:true});
 return [...rows].sort((a,b)=>{
  const left=value(a),right=value(b);
  if(left==null||right==null)return left==null&&right==null?collator.compare(a.name,b.name):left==null?1:-1;
  const order=typeof left==='number'&&typeof right==='number'?left-right:collator.compare(String(left),String(right));
  return (descending?-order:order)||collator.compare(a.name,b.name);
 });
}

function RiskBadge({level}:{level:RiskLevel}) {
 const {t}=useI18n();
 return <span className={`risk-badge risk-${level??'unknown'}`}>{t(level?labels[level]:'Sem medição')}</span>;
}

function RiskTable({rows,sectors=false}:{rows:RiskRow[];sectors?:boolean}) {
 const {t,language}=useI18n();
 const [sort,setSort]=useState<{key:SortKey;descending:boolean}>({key:'score',descending:true});
 const columns:[SortKey,string][]=sectors?[['name','Setor'],['total','Pessoas'],['score','Pontuação'],['risk_level','Risco']]:[['name','Nome'],['department','Setor'],['clicked','Cliques'],['reported','Reportes'],['completed','Conclusão de treinamento'],['score','Pontuação'],['risk_level','Risco']];
 const format=(value:number|null|undefined)=>value==null?t('Sem medição'):value.toLocaleString(language,{maximumFractionDigits:1});
 return <section className="bento-card risk-table-section"><h2>{t(sectors?'Risco por setor':'Risco por participante')}</h2>
 <div className="policy-table"><table><caption className="sr-only">{t('Clique no título da coluna para ordenar.')}</caption><thead><tr>{columns.map(([key,label])=><th key={key} scope="col" aria-sort={sort.key===key?(sort.descending?'descending':'ascending'):'none'}><button type="button" className="sort-column" onClick={()=>setSort({key,descending:sort.key===key?!sort.descending:key==='score'||key==='risk_level'})}>{t(label)} <span aria-hidden="true">{sort.key===key?(sort.descending?'↓':'↑'):'↕'}</span></button></th>)}</tr></thead>
 <tbody>{sortRiskRows(rows,sort.key,sort.descending,language).map(row=><tr key={row.id??row.name}>{columns.map(([key])=><td key={key}>{key==='risk_level'?<RiskBadge level={row.risk_level}/>:key==='score'?row.score==null?t('Sem medição'):`${format(row.score)} / 100`:key==='name'?row.name:key==='department'?row.department:key==='total'?row.total:row.indicators?.[key]?.rate==null?t('Sem medição'):`${format(row.indicators[key].rate)}%`}</td>)}</tr>)}{!rows.length&&<tr><td colSpan={columns.length}>{t('Nenhum registro encontrado.')}</td></tr>}</tbody></table></div></section>;
}

export function CampaignRisk({users,departments,risk}:{users:RiskRow[];departments:RiskRow[];risk:RiskSummary}) {
 const {t,language}=useI18n();
 return <div className="risk-dashboard">
  <div className="campaign-risk-grid"><section className={`bento-card campaign-kpi program-risk-card program-risk-${risk.risk_level??'unknown'}`}><p>{t('Índice de risco do programa')}</p><strong>{risk.score==null?t('Sem medição'):`${risk.score.toLocaleString(language,{maximumFractionDigits:1})} / 100`}</strong><RiskBadge level={risk.risk_level}/></section><section className="bento-card risk-band-card"><h2>{t('Faixas de risco')}</h2><div className="risk-band-key">{(['low','medium','high'] as const).map((level,i)=><div key={level}><RiskBadge level={level}/><span>{['0 ≤ R < 30','30 ≤ R < 60','60 ≤ R ≤ 100'][i]}</span></div>)}</div><p className="metric-note">{risk.measured} / {risk.total} {t('pessoas com pontuação')}</p><Popup title={t('Como o índice é calculado')}><p>{t('Média de: % de cliques, 100 − % de reportes e 100 − % de conclusão de treinamento. Quanto menor, melhor.')}</p><p>{t('A empresa e os setores usam a média das pessoas com as três dimensões medidas. Sem dados suficientes, não há classificação.')}</p><p>{t('Faixas locais do SAPO, sem equivalência a uma classificação oficial ou à probabilidade de incidente.')}</p><a href="#biblioteca/pt-risk-scoring">{t('Consultar o guia de pontuação de risco')}</a></Popup></section></div>
  <div className="risk-distributions">{[{rows:users,title:'Pessoas por risco'},{rows:departments,title:'Setores por risco'}].map(({rows,title})=>{return <section className="bento-card" key={title}><h2>{t(title)}</h2><div className="risk-counts">{(['high','medium','low'] as const).map(level=><div key={level}><RiskBadge level={level}/><strong>{rows.filter(row=>row.risk_level===level).length}</strong></div>)}</div><p className="metric-note">{rows.filter(row=>row.score==null).length} {t('Sem medição')}</p></section>;})}</div>
  <RiskTable rows={users}/><RiskTable rows={departments} sectors/>
 </div>;
}
