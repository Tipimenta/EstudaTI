import { LessonVisual } from '../components/LessonVisual'
import {useEffect,useRef,useState} from 'react'
import {api,go,onStudyChange,queryParam,useApi} from '../lib'
import {Empty,ErrorBox,Markdown,Meter,PageLoading,Spinner,useToast} from '../components/ui'
import {FlashcardSession,QuestionCard,type Card,type Question} from '../components/Practice'
import {LessonAudio} from '../components/LessonAudio'
type Wallet={crystals:number;lives:number;max_lives:number;life_cost:number;streak:number;best_streak:number;daily_done:boolean;day:string;daily_bonus:number;goals:{id:string;label:string;done:number;target:number}[]}
type Weekly={start:string;end:string;goals:{id:string;label:string;done:number;target:number;reward:number;claimed:boolean}[]}
function WeeklyPanel(){
 const {data,error,loading,reload}=useApi<Weekly>("/study/game/weekly");const [busy,setBusy]=useState(false);const toast=useToast()
 useEffect(()=>onStudyChange(()=>{void reload()}),[reload])
 async function claim(id:string){setBusy(true);try{await api("/study/game/weekly/claim",{body:{id}});void reload();toast("Cristais do desafio conquistados!")}catch(e){toast((e as Error).message,true)}finally{setBusy(false)}}
 if(loading&&!data)return <p className="small muted">Carregando desafios…</p>
 if(error)return <ErrorBox message={error} onRetry={reload}/>
 return <div className="stack">{data?.goals.map(g=><div key={g.id} className="stack" style={{gap:4}}><div className="row spread small"><strong>{g.label}</strong><span>{g.done}/{g.target}</span></div><Meter value={g.done/g.target}/>{g.claimed?<span className="small muted">Conquista resgatada ✓</span>:<button className="btn btn-sm" disabled={busy||g.done<g.target} onClick={()=>claim(g.id)}>Resgatar ◆ {g.reward}</button>}</div>)}<p className="small muted">Semana de segunda a domingo, horário de Brasília. Resgate antes da próxima semana; sem perda de vidas por desafios semanais.</p></div>
}
export function WalletPanel(){
 const [data,setData]=useState<Wallet|null>(null)
 const [error,setError]=useState('')
 const [busy,setBusy]=useState(false)
 const [weeklyOpen,setWeeklyOpen]=useState(false)
 const rev=useRef(0)
 const toast=useToast()
 async function refresh(){const n=++rev.current;try{const w=await api<Wallet>('/study/game');if(n===rev.current){setData(w);setError('')}}catch(e){if(n===rev.current)setError((e as Error).message)}}
 useEffect(()=>{let timer:ReturnType<typeof setTimeout>|undefined;const update=()=>{clearTimeout(timer);timer=setTimeout(refresh,300)};void refresh();const off=onStudyChange(update);const visible=()=>{if(document.visibilityState==='visible')update()};document.addEventListener('visibilitychange',visible);const tick=setInterval(visible,60000);return()=>{rev.current++;clearTimeout(timer);clearInterval(tick);off();document.removeEventListener('visibilitychange',visible)}},[])
 async function recover(){if(!data||busy||!window.confirm('Trocar '+data.life_cost+' cristais por uma vida permanente?'))return;setBusy(true);try{setData(await api<Wallet>('/study/game/recover',{body:{}}));toast('Uma vida recuperada!')}catch(e){toast((e as Error).message,true)}finally{setBusy(false)}}
 if(!data)return error?<div className="small muted">Progresso indisponível. <button className="btn btn-sm" onClick={refresh}>Tentar novamente</button></div>:<Spinner label="Carregando seu progresso…"/>
 return <section className="panel pad stack"><div className="row spread wrap">
 <div><span className="small muted">Cristais</span><h2 style={{color:'#087eaa'}}>◆ {data.crystals}</h2></div>
 <div><span className="small muted">Vidas permanentes</span><h2 style={{color:'#d64b58'}}>{'♥'.repeat(data.lives)}{'♡'.repeat(data.max_lives-data.lives)} <small>{data.lives}/{data.max_lives}</small></h2></div>
 <div><span className="small muted">Sequência</span><h2>🔥 {data.streak} {data.streak===1?'dia':'dias'}</h2></div></div>
 <h3>{data.daily_done?'Diária concluída ✓':'Sua missão diária'}</h3>
 <p className="small muted">{data.daily_done?'Bônus de '+data.daily_bonus+' cristais conquistado.':'Escolha um dos quatro objetivos até 23h59, horário de Brasília.'}</p>
 {!data.daily_done&&data.goals.map(g=><div className="stack" key={g.id} style={{gap:4}}><div className="row spread small"><span>{g.label}</span><strong>{g.done}/{g.target}</strong></div><Meter value={g.done/g.target}/><a className="small" href={g.id==='practice'?'#/questoes':g.id==='cards'?'#/flashcards':g.id==='lesson'?'#/trilha':'#/associacoes'}>Estudar</a></div>)}
 <div className="row wrap"><a className="btn btn-primary btn-sm" href="#/missao">Missão guiada</a>{data.lives<data.max_lives&&<button className="btn btn-sm" disabled={busy||data.crystals<data.life_cost} onClick={recover}>Recuperar vida · ◆ {data.life_cost}</button>}</div>
 <details onToggle={e=>setWeeklyOpen(e.currentTarget.open)}><summary>Desafios da semana</summary>{weeklyOpen&&<WeeklyPanel/>}</details>
 <details><summary className="small">Regras e recompensas</summary><p className="small muted">Aula nova +10; questão correta +2; flashcard bom ou fácil +1; associação correta +5; diária +10. Cada item premia no máximo uma vez ao dia; aula só na primeira conclusão. Duas vidas no início, sem reposição automática. Cada diária não concluída custa uma vida à meia-noite. A primeira falta protege a sequência, mas não conta como dia estudado. Ao perder a última vida, a sequência zera; cristais e aprendizado ficam. Erros não tiram vidas. Recupere uma vida por {data.life_cost} cristais. Você pode continuar estudando mesmo sem vidas. Recorde: {data.best_streak} dias.</p></details>
 </section>
}
type Lesson={id:number;name:string;subject:string;body:string;summary:string;minutes:number}
type Mission={lesson:Lesson;cards:Card[];questions:Question[];read:boolean;status:string}
export function MissionPage(){
 const tid=queryParam('topico');const {data,error,loading,reload}=useApi<Mission>('/study/mission'+(tid?'?topic_id='+encodeURIComponent(tid):''))
 if(loading&&!data)return <PageLoading/>
 if(error)return <div className="page"><ErrorBox message={error} onRetry={reload}/></div>
 if(!data)return null
 return <MissionRun key={data.lesson.id} data={data}/>
}
function MissionRun({data}:{data:Mission}){
 const [phase,setPhase]=useState(0),[recall,setRecall]=useState(''),[compare,setCompare]=useState(false),[busy,setBusy]=useState(false),[index,setIndex]=useState(0),[results,setResults]=useState<boolean[]>([])
 const toast=useToast()
 const headings=['Compreender','Explicar sem consultar','Recuperar da memória','Aplicar em questões','Consolidar']
 function next(p:number){setPhase(p);window.scrollTo({top:0})}
 async function finishReading(){setBusy(true);try{if(!data.read)await api('/topics/'+data.lesson.id+'/done',{body:{}});next(2)}catch(e){toast((e as Error).message,true)}finally{setBusy(false)}}
 return <div className="page narrow stack-lg"><header className="page-head"><div><div className="eyebrow">Missão guiada · {data.lesson.subject}</div><h1>{data.lesson.name.split(' · ').pop()}</h1><p>{headings[phase]} · etapa {phase+1} de 5</p></div></header><Meter value={(phase+1)/5}/>
 {phase===0&&<section className="panel pad-lg stack"><LessonAudio text={data.lesson.body}/><LessonVisual name={data.lesson.name}/><Markdown text={data.lesson.body}/><button className="btn btn-primary" onClick={()=>next(1)}>Fechar conteúdo e explicar</button></section>}
 {phase===1&&<section className="panel pad-lg stack"><h2>Explique com suas palavras</h2><p>Sem olhar a aula, escreva a ideia central e um exemplo. Compare com o resumo depois. O texto fica somente nesta sessão e não recebe avaliação de IA.</p><textarea className="textarea" rows={7} value={recall} onChange={e=>setRecall(e.target.value)} placeholder="Minha explicação..."/>{!compare?<button className="btn btn-primary" disabled={recall.trim().length<20} onClick={()=>setCompare(true)}>Comparar com o resumo</button>:<><Markdown text={data.lesson.summary||data.lesson.body}/><p className="small muted">Identifique o que esqueceu antes de continuar.</p><button className="btn btn-primary" disabled={busy} onClick={finishReading}>Continuar para cartões</button></>}<button className="btn btn-ghost" onClick={()=>next(0)}>Reler aula</button></section>}
 {phase===2&&<FlashcardSession cards={data.cards} onDone={()=>next(3)}/>}
 {phase===3&&<section className="panel pad-lg stack"><p className="small muted">Questão {index+1} de {data.questions.length}</p><QuestionCard key={data.questions[index].id} q={data.questions[index]} onAnswered={r=>setResults(x=>[...x,r.correct])}/>{results.length>index&&<button className="btn btn-primary" onClick={()=>index+1<data.questions.length?setIndex(index+1):next(4)}>{index+1<data.questions.length?'Próxima questão':'Concluir missão'}</button>}</section>}
 {phase===4&&<section className="panel pad-lg stack"><h2>Missão concluída</h2><p>{results.filter(Boolean).length} de {results.length} questões corretas. {data.cards.length} cartões avaliados. Volte às revisões em outro dia para consolidar.</p><WalletPanel/><a className="btn" href="#/revisao">Revisões</a><a className="btn btn-ghost" href="#/hoje">Voltar ao plano</a></section>}
 </div>
}
export function DiagnosticPage(){
 const [busy,setBusy]=useState(false);const toast=useToast()
 async function start(){setBusy(true);try{const r=await api<{id:number}>('/study/diagnostic',{body:{}});go('/simulado/'+r.id)}catch(e){toast((e as Error).message,true)}finally{setBusy(false)}}
 return <div className="page narrow stack"><h1>Diagnóstico por matéria</h1><section className="panel pad-lg stack"><p>Até 3 questões por matéria, priorizando assuntos diferentes. Faça sem consultar. É uma amostra curta, não uma previsão de aprovação.</p><button className="btn btn-primary" disabled={busy} onClick={start}>Começar diagnóstico</button></section></div>
}
type Hit={id:number;name:string;subject:string;snippet:string}
type Bookmark={id:number;topic_id:number;name:string;subject:string;excerpt:string}
export function LibraryPage(){
 const [term,setTerm]=useState(''),[query,setQuery]=useState('')
 const result=useApi<{items:Hit[];total:number}>(query?'/study/search?q='+encodeURIComponent(query):null)
 const bookmarks=useApi<{items:Bookmark[]}>('/study/bookmarks');const toast=useToast()
 async function remove(id:number){try{await api('/study/bookmarks/'+id,{method:'DELETE'});void bookmarks.reload()}catch(e){toast((e as Error).message,true)}}
 return <div className="page narrow stack-lg"><h1>Biblioteca pessoal</h1><InstallPanel/><section className="panel pad stack"><h2>Aulas offline</h2><p className="small muted">Salve até 30 aulas para ler sem conexão neste dispositivo. Apenas leitura; respostas, vidas e cristais precisam de internet. Ao trocar de conta ou sair, as cópias são apagadas.</p><a className="btn" href="/offline.html">Abrir aulas salvas</a></section><section className="panel pad-lg stack"><h2>Buscar dentro das aulas</h2><form className="row wrap" onSubmit={e=>{e.preventDefault();setQuery(term.trim())}}><input className="input" style={{flex:1}} value={term} onChange={e=>setTerm(e.target.value)} placeholder="Crase, DHCP, porcentagem…"/><button className="btn btn-primary" disabled={term.trim().length<2}>Buscar</button></form>{result.loading&&<Spinner/>}{result.error&&<ErrorBox message={result.error} onRetry={result.reload}/>} {result.data&&<><p className="small muted">{result.data.total} aulas encontradas · até 30 exibidas</p>{result.data.items.map(r=><a key={r.id} href={'#/topico/'+r.id}><strong>{r.name}</strong><p className="small muted">{r.subject} · {r.snippet}</p></a>)}</>}</section><section className="panel pad-lg stack"><h2>Meus favoritos</h2>{bookmarks.error&&<ErrorBox message={bookmarks.error} onRetry={bookmarks.reload}/>} {bookmarks.data?.items.length?bookmarks.data.items.map(b=><div key={b.id} className="row spread"><a href={'#/topico/'+b.topic_id}><strong>{b.name}</strong><p className="small muted">{b.excerpt||b.subject}</p></a><button className="btn btn-sm" onClick={()=>remove(b.id)}>Remover</button></div>):<p className="small muted">Salve aulas durante a leitura.</p>}</section></div>
}
export function MapPage(){
 const tid=queryParam('topico');const {data,error,loading,reload}=useApi<{root:{id:number;name:string};related:{id:number;name:string;reason:string}[]}>(tid?'/study/map/'+encodeURIComponent(tid):null)
 if(loading&&!data)return <PageLoading/>
 if(error)return <div className="page"><ErrorBox message={error} onRetry={reload}/></div>
 if(!data)return <div className="page"><Empty title="Escolha uma aula"><a href="#/trilha">Abrir trilha</a></Empty></div>
 return <div className="page narrow stack-lg"><h1>Mapa de conhecimento</h1><a className="panel pad-lg" href={'#/topico/'+data.root.id}><strong>{data.root.name}</strong></a><div style={{display:'grid',gridTemplateColumns:'repeat(auto-fit,minmax(150px,1fr))',gap:12}}>{data.related.map(t=><div className="stack" key={t.id}><div style={{height:24,borderLeft:'2px solid currentColor',opacity:.3,margin:'0 auto'}}/><button className="btn" onClick={()=>go('/mapa?topico='+t.id)}>{t.name.split(' · ').pop()}</button><p className="small muted" style={{textAlign:'center'}}>{t.reason}</p><a className="small" href={'#/topico/'+t.id}>Abrir aula</a></div>)}</div>{!data.related.length&&<p className="muted">Ainda não há relações cadastradas.</p>}</div>
}

type InstallEvent=Event&{prompt:()=>Promise<void>;userChoice:Promise<{outcome:string}>}
function InstallPanel(){
 const [event,setEvent]=useState<InstallEvent|null>(null)
 const [installed,setInstalled]=useState(()=>window.matchMedia('(display-mode: standalone)').matches)
 useEffect(()=>{const handler=(e:Event)=>{e.preventDefault();setEvent(e as InstallEvent)};const done=()=>{setInstalled(true);setEvent(null)};window.addEventListener('beforeinstallprompt',handler);window.addEventListener('appinstalled',done);return()=>{window.removeEventListener('beforeinstallprompt',handler);window.removeEventListener('appinstalled',done)}},[])
 return <section className="panel pad stack"><h2>EstudaTI no celular</h2>{installed?<p>Aplicativo instalado.</p>:<><p className="small muted">Instale pelo menu do navegador: no Android, “Instalar aplicativo” ou “Adicionar à tela inicial”; no iPhone, Safari → Compartilhar → Adicionar à Tela de Início.</p>{event&&<button className="btn btn-primary" onClick={async()=>{await event.prompt();const r=await event.userChoice;setEvent(null);if(r.outcome==='accepted')setInstalled(true)}}>Instalar EstudaTI</button>}</>}</section>
}
