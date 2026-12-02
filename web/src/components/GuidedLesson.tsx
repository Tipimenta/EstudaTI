import { useEffect, useRef, useState } from 'react'
import { Markdown } from './ui'

export type GuidedLesson = {
  simple:string; association:string; steps:string[]; example:string; solution:string
  trap:string; recall:string; answer:string; depth:string
}

export function GuidedIntro({ guide }: {guide: GuidedLesson}) {
  const [show,setShow]=useState(false)
  const [example,setExample]=useState(false)
  return <div className="guided-lesson stack">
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
  useEffect(()=>{
    const nodes=Array.from(root.current?.querySelectorAll('h2,h3')||[])
    const entries=nodes.map((node,i)=>{
      const id='lesson-'+topicId+'-section-'+i
      node.id=id
      return {id,title:node.textContent||'Seção '+(i+1),level:node.tagName==='H3'?3:2}
    })
    setHeadings(entries)
  },[body,topicId])
  return <div>
    {headings.length>1&&<details className="lesson-index"><summary>Índice da teoria · {headings.length} seções</summary>
      <nav aria-label="Seções da aula">{headings.map(h=><button type="button" key={h.id} className={h.level===3?'index-sub':''} onClick={()=>document.getElementById(h.id)?.scrollIntoView({block:'start',behavior:'smooth'})}>{h.title}</button>)}</nav>
    </details>}
    <div ref={root} className="reader-source"><Markdown text={body}/></div>
  </div>
}

export function narratedGuide(guide:GuidedLesson|null|undefined){
  return guide?[guide.simple,guide.association,...guide.steps,guide.example,guide.solution,guide.trap,guide.recall,guide.depth].join('\n\n'):''
}
