import { useEffect, useRef, useState } from 'react'
import { Markdown } from './ui'
import { splitLesson } from './lessonSections'

export type GuidedLesson = {
  simple:string; association:string; steps:string[]; example:string; solution:string
  trap:string; recall:string; answer:string; depth:string; adapted_from?:string
}

export function GuidedIntro({ guide }: {guide: GuidedLesson}) {
  const [show,setShow]=useState(false)
  const [example,setExample]=useState(false)
  return <div className="guided-lesson stack">
    {guide.adapted_from&&<p className="tiny muted">Revisão de conceitos em comum com {guide.adapted_from}. O exemplo resolvido foi adaptado para esta aula; consulte a teoria completa para os detalhes próprios.</p>}
    <section className="guided-block">
      <span className="guided-kicker">1 · Comece por aqui</span>
      <h2>Entenda de forma simples</h2>
      <p>{guide.simple}</p>
      <h3>Aprenda por associação</h3>
      <p>{guide.association}</p>
    </section>
    <section className="guided-block">
      <span className="guided-kicker">2 · Método</span>
      <h2>Como resolver</h2>
      <ol className="guided-steps">{guide.steps.map((step,i)=><li key={i}><span aria-hidden="true">{i+1}</span><div>{step}</div></li>)}</ol>
    </section>
    <section className="guided-block">
      <span className="guided-kicker">3 · Exemplo</span>
      <h2>Resolva comigo</h2>
      <p>{guide.example}</p>
      <button className="btn btn-sm" aria-expanded={example} onClick={()=>setExample(v=>!v)}>{example?'Ocultar resolução':'Ver resolução passo a passo'}</button>
      {example&&<p className="guided-solution">{guide.solution}</p>}
    </section>
    <section className="guided-block guided-trap">
      <h2>Atenção à pegadinha</h2><p>{guide.trap}</p>
    </section>
    <section className="guided-block">
      <span className="guided-kicker">4 · Recuperação ativa</span>
      <h2>Agora tente sozinho</h2>
      <p>{guide.recall}</p>
      <p className="small muted">Responda mentalmente antes de conferir. Este exercício de leitura não altera seus pontos.</p>
      <button className="btn btn-sm" aria-expanded={show} onClick={()=>setShow(v=>!v)}>{show?'Ocultar resposta':'Conferir minha resposta'}</button>
      {show&&<p className="guided-solution">{guide.answer}</p>}
    </section>
    <div className="guided-depth"><strong>Continue na teoria completa</strong><p>{guide.depth} O texto original, exemplos e exceções estão abaixo.</p></div>
  </div>
}

/** Índice baseado nos títulos reais renderizados pelo Markdown. Não reescreve o material. */
export function LessonText({ body, topicId }: {body:string; topicId:number}) {
  const root=useRef<HTMLDivElement>(null)
  const [headings,setHeadings]=useState<{id:string; title:string; level:number}[]>([])
  const sections=splitLesson(body)
  const names={base:'Fundamentos',example:'Exemplo e aplicação',trap:'Atenção na prova',review:'Revisão e fixação',depth:'Aprofundamento',theory:'Teoria'}
  useEffect(()=>{
    const nodes=Array.from(root.current?.querySelectorAll('h2,h3')||[])
    setHeadings(nodes.map((node,i)=>{
      const id='lesson-'+topicId+'-section-'+i
      node.id=id
      return {id,title:node.textContent||'Seção '+(i+1),level:node.tagName==='H3'?3:2}
    }))
  },[body,topicId])
  return <div>
    <div className="lesson-format"><strong>Teoria completa</strong></div>
    {headings.length>1&&<details className="lesson-index"><summary>Índice da teoria · {headings.length} títulos</summary>
      <nav aria-label="Seções da aula">{headings.map(h=><button type="button" key={h.id} className={h.level===3?'index-sub':''} onClick={()=>document.getElementById(h.id)?.scrollIntoView({block:'start',behavior:'smooth'})}>{h.title}</button>)}</nav>
    </details>}
    <div ref={root} className="reader-source">
      {sections.map((s,i)=><section className={'lesson-section lesson-section-'+s.kind} key={i}>
        <span className="section-kind" aria-hidden="true">{i+1}/{sections.length} · {names[s.kind]}</span>
        <Markdown text={s.markdown}/>
      </section>)}
    </div>
  </div>
}

export function QuickRecall({cards}:{cards:{id:number;front:string;back:string}[]}){
  const [index,setIndex]=useState(0)
  const [revealed,setRevealed]=useState(false)
  const card=cards[index]
  if(!card)return null
  return <section className="guided-block stack" aria-label="Revisão rápida">
    <span className="guided-kicker">Fixação · {index+1}/{cards.length}</span>
    <h2>Explique sem consultar</h2>
    <Markdown text={card.front}/>
    <button className="btn" aria-expanded={revealed} onClick={()=>setRevealed(v=>!v)}>{revealed?'Ocultar resposta':'Conferir resposta'}</button>
    {revealed&&<div className="guided-solution"><Markdown text={card.back}/></div>}
    <div className="row wrap spread"><button className="btn btn-sm" disabled={index===0} onClick={()=>{setIndex(i=>i-1);setRevealed(false)}}>Anterior</button><button className="btn btn-sm" disabled={index===cards.length-1} onClick={()=>{setIndex(i=>i+1);setRevealed(false)}}>Próximo</button></div>
    <p className="tiny muted">Cartões publicados desta aula. Esta leitura não registra notas, cristais ou revisão espaçada; use a aba Flashcards para avaliação.</p>
  </section>
}

export function narratedGuide(guide:GuidedLesson|null|undefined){
  return guide?[guide.simple,guide.association,...guide.steps,guide.example,guide.solution,guide.trap,guide.recall,guide.depth].join('\n\n'):''
}


export type LessonSourceReview = {title:string;reference:string;urls:string[];explanation:string;question:string;answer:string;date:string;scope:string}

export function SourceReview({review}:{review:LessonSourceReview}){
  const [show,setShow]=useState(false)
  return <section className="guided-block guided-trap stack" style={{marginBottom:16}} aria-label="Precisão e referências">
    <span className="guided-kicker">Precisão para a prova · {review.date.split('-').reverse().join('/')}</span>
    <h2>{review.title}</h2>
    <p>{review.explanation}</p>
    <strong>Teste rápido</strong><p>{review.question}</p>
    <button className="btn btn-sm" aria-expanded={show} onClick={()=>setShow(x=>!x)}>{show?'Ocultar resposta':'Conferir resposta'}</button>
    {show&&<p className="guided-solution">{review.answer}</p>}
    <details><summary>Fonte primária e escopo da conferência</summary>
      <p className="small">{review.reference}</p>
      {review.urls.filter(u=>u.startsWith('https://')).map((u,i)=><p key={u}><a href={u} target="_blank" rel="noopener noreferrer">Consultar referência {i+1} ↗</a></p>)}
      <p className="tiny muted">{review.scope}. A teoria e as demais questões podem exigir revisão adicional.</p>
    </details>
  </section>
}
