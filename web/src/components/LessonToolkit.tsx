import { useState } from 'react'
import type { GuidedLesson } from './GuidedLesson'

export type GlossaryTerm={term:string;meaning:string;area:string}
export type Comparison={title:string;rows:string[][]}
export type Prerequisite={id:number;name:string;done:boolean}
export type Retention={scheduled:number;due:number;next_due:string|null}

export function LessonToolkit({guide,glossary=[],comparison,prerequisites=[],retention,onReview}:{
  guide?:GuidedLesson|null;glossary?:GlossaryTerm[];comparison?:Comparison|null;prerequisites?:Prerequisite[];retention?:Retention;onReview:()=>void
}){
  const [query,setQuery]=useState('')
  const [selected,setSelected]=useState<string|null>(null)
  const normalized=(s:string)=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
  const visible=glossary.filter(t=>normalized(t.term+' '+t.meaning).includes(normalized(query)))
  const term=glossary.find(t=>t.term===selected)
  return <div className="stack lesson-toolkit">
    {!!prerequisites.length&&<section className="guided-block stack">
      <h2>Antes desta aula</h2>
      <p className="small muted">Reveja estes fundamentos se tiver dificuldade. Não é obrigatório concluir para continuar.</p>
      {prerequisites.map(t=><a className="hub-row" key={t.id} href={'#/topico/'+t.id}><span className="hub-copy"><strong>{t.name}</strong><span>{t.done?'Aula marcada como concluída':'Fundamento recomendado'}</span></span><span aria-hidden="true">→</span></a>)}
    </section>}
    {guide&&<details className="guided-block"><summary>Mapa de estudo · o caminho do raciocínio</summary>
      <div className="study-map">
        <div className="study-map-node"><strong>Ideia central</strong><p>{guide.simple}</p></div>
        {guide.steps.map((s,i)=><div key={i} className="study-map-node"><strong>Passo {i+1}</strong><p>{s}</p></div>)}
        <div className="study-map-node"><strong>Confira o erro comum</strong><p>{guide.trap}</p></div>
      </div>
      <p className="tiny muted">Mapa de sequência derivado do guia desta aula; não substitui a teoria.</p>
    </details>}
    {!!glossary.length&&<details className="guided-block"><summary>Glossário desta aula · {glossary.length} termos</summary>
      <p className="small muted">Toque em um termo para consultar seu significado sem sair da aula.</p>
      <input className="input" aria-label="Buscar no glossário" placeholder="Buscar termo ou significado" value={query} onChange={e=>{setQuery(e.target.value);setSelected(null)}}/>
      <div className="row wrap" role="group" aria-label="Termos do glossário">{visible.map(t=><button key={t.term} type="button" className={'btn btn-sm '+(selected===t.term?'btn-primary':'')} aria-pressed={selected===t.term} onClick={()=>setSelected(selected===t.term?null:t.term)}>{t.term}</button>)}</div>
      {!visible.length&&<p className="small muted">Nenhum termo encontrado.</p>}
      {term&&<div className="guided-solution" aria-live="polite"><strong>{term.term}</strong><p>{term.meaning}</p><span className="tiny muted">{term.area}</span></div>}
    </details>}
    {comparison&&<details className="guided-block"><summary>Compare e memorize · {comparison.title}</summary>
      <div className="lesson-comparison">{comparison.rows.map((r,i)=><div key={i} className="lesson-comparison-row"><strong>{r[0]}</strong><div>{r[1]}</div><span className="small muted">{r[2]}</span></div>)}</div>
    </details>}
    {retention&&retention.scheduled>0&&<section className="guided-block stack">
      <h2>Revisão espaçada desta aula</h2>
      <p><strong>{retention.due}</strong> de {retention.scheduled} cartões agendados estão prontos para revisão.</p>
      {retention.next_due&&<p className="small muted">Data mais antiga agendada: {retention.next_due.slice(0,10).split('-').reverse().join('/')}. A próxima data muda conforme a lembrança avaliada.</p>}
      <button className="btn btn-sm" onClick={onReview}>Revisar flashcards da aula</button>
      <p className="tiny muted">Usa a agenda real do sistema, sem duplicar pontos ou impor intervalos fixos.</p>
    </section>}
  </div>
}
