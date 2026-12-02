import {lazy,Suspense,useState} from 'react'
import {matchingVisuals} from '../visual/catalog'
import '../visual/visual.css'
const VisualLab=lazy(()=>import('../visual/VisualLab'))
const VisualChallenge=lazy(()=>import('../visual/VisualChallenge'))
const kinds={laboratorio:'Laboratório interativo',animacao:'Animação passo a passo',diagrama:'Diagrama explorável',timeline:'Linha do tempo'}
export function LessonVisual({name}:{name:string}){
 const list=matchingVisuals(name)
 const [open,setOpen]=useState(false),[selected,setSelected]=useState(0)
 if(!list.length)return null
 const r=list[Math.min(selected,list.length-1)]
 return <section className="lesson-visual panel pad stack" aria-label="Aprender visualmente"><div className="row spread wrap"><div><div className="visual-kicker">APRENDER VISUALMENTE</div><h3>{list.length===1?r.title:list.length+' recursos visuais desta aula'}</h3><p className="small muted">Explore o conceito e veja o que muda. Sem sair da aula.</p></div><button className="btn btn-sm" aria-expanded={open} onClick={()=>setOpen(!open)}>{open?'Recolher':'Explorar'}</button></div>{open&&<><div className="visual-picker">{list.map((v,i)=><button type="button" key={v.id} aria-pressed={r.id===v.id} className="btn btn-sm" onClick={()=>setSelected(i)}>{v.title}</button>)}</div><div className="visual-kicker">{kinds[r.kind]}</div><Suspense fallback={<p className="small muted">Carregando demonstração…</p>}><VisualLab key={r.id} resource={r}/><VisualChallenge key={"challenge-"+r.id} resourceId={r.id}/></Suspense><p className="tiny muted">Demonstração didática simplificada. A exploração é livre; os desafios podem premiar o primeiro acerto.</p></>}</section>
}
