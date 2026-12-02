import { useEffect, useRef, useState, type ReactNode } from 'react'
import { api, LETTERS, pct } from '../lib'
import { Empty, ErrorBox, Icon, Markdown, Spinner, useToast } from './ui'

export type Question = {
  id: number; kind: 'multipla' | 'certo_errado'; statement: string; options: string[]; banca: string; year: number | null
  origin: string; source: string; subject: string; topic: string; topic_id: number | null
  answer?: string; explanation?: string; rationales?: string[]; difficulty?: string
}
type Reveal = Question & { correct: boolean; chosen: string; answer: string; explanation: string; rationales: string[]; crowd?: { answered: number; accuracy: number | null } }

const ORIGIN: Record<string, string> = { autoral: 'Autoral', ia: 'Gerada por IA', oficial: 'Prova oficial', adaptada: 'Adaptada' }

export function QuestionMeta({ q }: { q: Question }) {
  return (
    <div className="q-meta">
      {q.subject && <span className="chip ink">{q.subject}</span>}
      {q.banca && <span className="chip">{q.banca}{q.year ? ` ${q.year}` : ''}</span>}
      <span className="chip">{ORIGIN[q.origin] || q.origin}</span>
      {q.difficulty&&<span className="chip">{({basica:"Básica",intermediaria:"Intermediária",avancada:"Avançada",sem_amostra:"Sem amostra"} as Record<string,string>)[q.difficulty]}</span>}
      {q.topic && <span className="tiny muted">{q.topic}</span>}
    </div>
  )
}

export function Options({ q, chosen, onChoose, reveal }: { q: Question; chosen: string; onChoose?: (l: string) => void; reveal?: { answer: string; rationales?: string[] } }) {
  if (q.kind === 'certo_errado') {
    return (
      <div className="ce-row">
        {[['C', 'Certo'], ['E', 'Errado']].map(([l, label]) => {
          const cls = reveal ? (l === reveal.answer ? 'is-right' : l === chosen ? 'is-wrong' : '') : ''
          return (
            <button key={l} className={`option ${cls}`} aria-pressed={!reveal && chosen === l} disabled={!!reveal || !onChoose}
              onClick={() => onChoose?.(chosen === l ? '' : l)}>
              <span className="bubble">{l}</span><span className="opt-text">{label}</span>
            </button>
          )
        })}
      </div>
    )
  }
  return (
    <div role="group" aria-label="Alternativas">
      {q.options.map((text, i) => {
        const l = LETTERS[i]
        const cls = reveal ? (l === reveal.answer ? 'is-right' : l === chosen ? 'is-wrong' : '') : ''
        const why = reveal?.rationales?.[i]
        return (
          <button key={l} className={`option ${cls}`} aria-pressed={!reveal && chosen === l} disabled={!!reveal || !onChoose}
            onClick={() => onChoose?.(chosen === l ? '' : l)}>
            <span className="bubble">{l}</span>
            <span className="opt-text">{text}{why && <span className="why">{why}</span>}</span>
          </button>
        )
      })}
    </div>
  )
}

/** Uma questão com resposta imediata, explicação e "Não entendi" (IA). */
function PersonalQuestionNotes({ questionId }: {questionId:number}){
  const [data,setData]=useState<{favorite:boolean;notes:string}|null>(null)
  const [draft,setDraft]=useState('')
  const [error,setError]=useState('')
  const [busy,setBusy]=useState(false)
  const [revision,setRevision]=useState(0)
  const toast=useToast()
  useEffect(()=>{
    let alive=true
    setData(null);setError('')
    api<{favorite:boolean;notes:string}>(`/questions/${questionId}/notebook`,{fresh:true})
      .then(r=>{if(alive){setData(r);setDraft(r.notes)}})
      .catch(e=>{if(alive)setError((e as Error).message)})
    return ()=>{alive=false}
  },[questionId,revision])
  async function save(patch:{favorite?:boolean;notes?:string}){
    if(!data||busy)return
    setBusy(true)
    try{
      const r=await api<{favorite:boolean;notes:string}>(`/questions/${questionId}/notebook`,{body:patch})
      setData(r)
      if(patch.notes!==undefined)setDraft(r.notes)
      toast(patch.notes!==undefined?'Anotação salva':r.favorite?'Questão favoritada':'Questão removida dos favoritos')
    }catch(e){toast((e as Error).message,true)}finally{setBusy(false)}
  }
  return <div className="stack" style={{margin:'10px 0'}}>
    {error?<div className="row wrap"><span className="small muted">Não foi possível carregar suas anotações.</span><button className="btn btn-sm" onClick={()=>setRevision(x=>x+1)}>Tentar novamente</button></div>:!data?<span className="tiny muted">Carregando caderno pessoal…</span>:<>
      <button type="button" className="btn btn-sm" aria-pressed={data.favorite} disabled={busy} onClick={()=>save({favorite:!data.favorite})}>{data.favorite?'★ Favoritada':'☆ Favoritar questão'}</button>
      <details className="guided-block"><summary>Minha anotação {data.notes?'· salva':''}{draft!==data.notes?' · não salva':''}</summary>
        <p className="tiny muted">Anotação privada, disponível na sua conta. Salve antes de sair.</p>
        <textarea className="input" rows={3} aria-label="Anotação pessoal da questão" maxLength={5000} value={draft} onChange={e=>setDraft(e.target.value)} disabled={busy}/>
        <div className="row spread wrap"><span className="tiny muted">{draft.length}/5000</span><button type="button" className="btn btn-sm" disabled={busy||draft===data.notes} onClick={()=>save({notes:draft})}>Salvar anotação</button></div>
      </details>
    </>}
  </div>
}

export function QuestionCard({ q, onAnswered, context = 'treino', aiEnabled }: { q: Question; onAnswered?: (r: Reveal) => void; context?: string; aiEnabled?: boolean }) {
  const [chosen, setChosen] = useState('')
  const [reveal, setReveal] = useState<Reveal | null>(null)
  const [busy, setBusy] = useState(false)
  const [explain, setExplain] = useState<{ loading: boolean; text: string; source: string }>({ loading: false, text: '', source: '' })
  const started = useRef(Date.now())
  const submitLock = useRef(false)
  const toast = useToast()

  useEffect(() => { setChosen(''); setReveal(null); setExplain({ loading: false, text: '', source: '' }); started.current = Date.now() }, [q.id])

  async function submit() {
    if (!chosen || busy || reveal || submitLock.current) return
    submitLock.current = true
    setBusy(true)
    try {
      const r = await api<Reveal>(`/questions/${q.id}/answer`, { body: { chosen, seconds: Math.round((Date.now() - started.current) / 1000), context } })
      setReveal(r)
      onAnswered?.(r)
    } catch (e) { toast((e as Error).message, true) } finally { submitLock.current = false; setBusy(false) }
  }

  async function askWhy(useAI = false) {
    setExplain({ loading: true, text: '', source: '' })
    try {
      const r = await api<{ explanation: string; source: string }>(`/questions/${q.id}/explain`, {
        body: { chosen, use_ai: useAI },
      })
      setExplain({ loading: false, text: r.explanation, source: r.source })
    } catch (e) {
      setExplain({ loading: false, text: '', source: '' })
      toast((e as Error).message, true)
    }
  }

  // atalhos: letras para escolher, Enter para responder
  useEffect(() => {
    const k = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT')) return
      if (reveal) return
      const key = e.key.toUpperCase()
      if (q.kind === 'certo_errado' && (key === 'C' || key === 'E')) setChosen(key)
      else if (q.kind === 'multipla' && LETTERS.slice(0, q.options.length).includes(key)) setChosen(key)
      else if (e.key === 'Enter' && chosen) submit()
    }
    window.addEventListener('keydown', k)
    return () => window.removeEventListener('keydown', k)
  })

  return (
    <article>
      <QuestionMeta q={q} />
      <PersonalQuestionNotes key={q.id} questionId={q.id}/>
      <p className="q-statement">{q.statement}</p>
      <Options q={q} chosen={reveal ? reveal.chosen : chosen} onChoose={setChosen} reveal={reveal || undefined} />
      {!reveal && (
        <div className="row spread wrap" style={{ marginTop: 16 }}>
          <span className="tiny muted">Dica: use as teclas {q.kind === 'certo_errado' ? 'C/E' : 'A–E'} e Enter.</span>
          <button className="btn btn-primary" disabled={!chosen || busy} onClick={submit}>{busy ? 'Conferindo…' : 'Responder'}</button>
        </div>
      )}
      {reveal && (
        <div className={`feedback ${reveal.correct ? 'ok' : 'bad'}`} aria-live="polite">
          <h3>{reveal.correct ? 'Você acertou.' : `Resposta certa: ${reveal.answer === 'X' ? 'questão anulada' : reveal.answer}`}</h3>
          {reveal.explanation && <Markdown text={reveal.explanation} className="small" />}
          {reveal.crowd?.answered && reveal.crowd.answered > 3 ? <p className="tiny muted" style={{ marginTop: 8 }}>{pct(reveal.crowd.accuracy)} de acerto entre {reveal.crowd.answered} respostas na plataforma.</p> : null}
          {!explain.text && (
            <button className="btn btn-sm" style={{ marginTop: 12 }} onClick={() => askWhy(false)} disabled={explain.loading}>
              {explain.loading ? <Spinner label="Explicando…" /> : <><Icon name="chat" /> Não entendi — explicar</>}
            </button>
          )}
          {explain.text && <div className="panel pad" style={{ marginTop: 12 }}>
            <Markdown text={explain.text} className="lesson small" />
            <p className="tiny muted" style={{ marginTop: 8 }}>
              {explain.source === 'ai' ? 'Explicação por IA: confira informações sensíveis e fontes oficiais.' :
                explain.source === 'editorial' ? 'Explicação autoral cadastrada — sem gastar créditos.' :
                'Ainda não existe justificativa detalhada para esta questão.'}
            </p>
          </div>}
          {aiEnabled && reveal && <button className="btn btn-sm btn-ghost"
            style={{ marginTop: 10 }} disabled={explain.loading} onClick={() => askWhy(true)}>
            <Icon name="spark" /> Explicar todas as alternativas com IA (usa créditos)
          </button>}
        </div>
      )}
    </article>
  )
}

/** Segunda tentativa local: reforça o conceito sem gravar acerto, tempo ou recompensa. */
function RetryQuestion({ q, original, onNext }: { q: Question; original: Reveal; onNext: (correct: boolean) => void }) {
  const [choice,setChoice]=useState('')
  const [checked,setChecked]=useState(false)
  const correct=choice===original.answer
  return <div className="panel pad-lg stack">
    <QuestionMeta q={q}/>
    <p className="q-statement">{q.statement}</p>
    <Options q={q} chosen={choice} onChoose={setChoice} reveal={checked?original:undefined}/>
    {!checked ? <button className="btn btn-primary" disabled={!choice} onClick={()=>setChecked(true)}>Conferir segunda tentativa</button> : <>
      <div className={'feedback '+(correct?'ok':'bad')}>
        <h3>{correct?'Acertou no reforço!':'Ainda precisa revisar · resposta '+original.answer}</h3>
        {original.explanation&&<Markdown text={original.explanation} className="small"/>}
      </div>
      <div className="row wrap">{q.topic_id!=null&&<a className="btn btn-sm" href={'#/topico/'+q.topic_id} target="_blank" rel="noopener noreferrer">Abrir aula em outra aba</a>}
        <button className="btn btn-primary" onClick={()=>onNext(correct)}>Continuar</button></div>
    </>}
  </div>
}

/** Sequência com diagnóstico por tópico e reforço opcional ao final. */
export function PracticeSession({ load, title, onExit, aiEnabled, context = 'treino', emptyAction }: {
  load: () => Promise<{ questions: Question[]; available?: number }>; title?: string; onExit?: () => void; aiEnabled?: boolean; context?: string; emptyAction?: ReactNode
}) {
  const [qs, setQs] = useState<Question[] | null>(null)
  const [error, setError] = useState('')
  const [i, setI] = useState(0)
  const [results, setResults] = useState<Reveal[]>([])
  const [answered, setAnswered] = useState(false)
  const [retryIndex,setRetryIndex]=useState<number|null>(null)
  const [retryResults,setRetryResults]=useState<boolean[]>([])

  async function start() {
    setQs(null); setError(''); setI(0); setResults([]); setAnswered(false); setRetryIndex(null); setRetryResults([])
    try { setQs((await load()).questions) } catch (e) { setError((e as Error).message) }
  }
  useEffect(() => { start() }, []) // eslint-disable-line react-hooks/exhaustive-deps

  if (error) return <ErrorBox message={error} onRetry={start} />
  if (!qs) return <div className="panel pad-lg"><Spinner label="Separando as questões…" /></div>
  if (!qs.length) return <div className="panel"><Empty title="Nenhuma questão por aqui" action={emptyAction}>Não há questões com esse filtro. Tente outro modo ou outra matéria.</Empty></div>

  const missed=results.flatMap((r,index)=>!r.correct?[{q:qs[index],r}]:[])
  const done = i >= qs.length
  if (done && retryIndex!==null && retryIndex<missed.length) {
    const item=missed[retryIndex]
    return <div className="stack">
      <div className="row spread"><strong>Reforço dos erros</strong><span className="small muted">{retryIndex+1}/{missed.length}</span></div>
      <p className="small muted">Tente recuperar o raciocínio sem consultar. Esta tentativa não altera seu histórico, revisão ou cristais.</p>
      <RetryQuestion key={item.q.id+'-'+retryIndex} q={item.q} original={item.r} onNext={ok=>{setRetryResults(v=>[...v,ok]);setRetryIndex(n=>(n??0)+1)}}/>
      <button className="btn" onClick={()=>setRetryIndex(missed.length)}>Encerrar reforço</button>
    </div>
  }
  if (done) {
    const ok = results.filter(r=>r.correct).length
    const byTopic=new Map<number,{name:string;total:number;misses:number}>()
    qs.forEach((q,k)=>{
      if(q.topic_id==null)return
      const entry=byTopic.get(q.topic_id)||{name:q.topic||q.subject,total:0,misses:0}
      entry.total++
      if(!results[k]?.correct)entry.misses++
      byTopic.set(q.topic_id,entry)
    })
    const focus=[...byTopic.entries()].filter(([,v])=>v.misses>0).sort((a,b)=>b[1].misses-a[1].misses||b[1].misses/b[1].total-a[1].misses/a[1].total)
    return (
      <div className="panel pad-lg stack">
        <h2>{ok === qs.length ? 'Gabaritou!' : `${ok} de ${qs.length} certas`}</h2>
        <p className="muted">{pct(ok / qs.length)} de acerto na primeira tentativa. Os erros foram registrados para a revisão espaçada.</p>
        <div className="progress-steps">{results.map((r, k) => <i key={k} className={r.correct ? 'ok' : 'bad'} />)}</div>
        {retryResults.length>0&&<div className="panel pad"><strong>Reforço: {retryResults.filter(Boolean).length}/{retryResults.length} recuperadas</strong><p className="tiny muted">Resultado separado da pontuação original, sem nova recompensa ou alteração da revisão.</p></div>}
        {missed.length>0&&retryIndex===null&&<button className="btn btn-primary btn-block" onClick={()=>setRetryIndex(0)}>Refazer {missed.length} {missed.length===1?'questão errada':'questões erradas'} agora</button>}
        {focus.length>0&&<section className="stack"><h3>O que estudar depois</h3>{focus.map(([tid,v])=><div className="row spread wrap" key={tid}><div><strong>{v.name}</strong><p className="small muted">{v.misses} de {v.total} erradas</p></div><a className="btn btn-sm" href={'#/topico/'+tid}>Reestudar</a></div>)}</section>}
        {missed.length>0&&<details><summary>Conferir explicações dos erros</summary><div className="stack">{missed.map(({q,r})=><div className="panel pad stack" key={q.id}><strong>{q.statement}</strong><p className="small">Sua resposta: {r.chosen} · Gabarito: {r.answer}</p><Options q={q} chosen={r.chosen} reveal={r}/>{r.explanation&&<Markdown text={r.explanation} className="small"/>}</div>)}</div></details>}
        <div className="row wrap">
          <button className="btn btn-primary" onClick={start}>Fazer mais questões</button>
          {onExit && <button className="btn" onClick={onExit}>Voltar</button>}
        </div>
      </div>
    )
  }
  return (
    <div>
      {title && <h2 style={{ marginBottom: 12 }}>{title}</h2>}
      <div className="progress-steps" aria-label={`Questão ${i + 1} de ${qs.length}`}>
        {qs.map((_, k) => <i key={k} className={k < results.length ? (results[k].correct ? 'ok' : 'bad') : k === i ? 'now' : ''} />)}
      </div>
      <div className="panel pad-lg">
        <p className="tiny muted" style={{ marginBottom: 8 }}>Questão {i + 1} de {qs.length}</p>
        <QuestionCard key={qs[i].id+'-'+i} q={qs[i]} aiEnabled={aiEnabled} context={context} onAnswered={r => { setResults(x => [...x.slice(0,i), r]); setAnswered(true) }} />
        {answered && (
          <div className="row" style={{ justifyContent: 'flex-end', marginTop: 16 }}>
            <button className="btn btn-primary" autoFocus onClick={() => { setI(i + 1); setAnswered(false) }}>
              {i + 1 < qs.length ? 'Próxima questão' : 'Ver resultado'}
            </button>
          </div>
        )}
      </div>
    </div>
  )
}

export type Card = { id: number; front: string; back: string; topic?: string; subject?: string }

type GradeChoice = { grade: number; due: string; interval_days: number; unchanged: boolean }
type GradePreview = { today: string; choices: GradeChoice[] }
const CARD_GRADES = [
  { label: 'Não lembrei', description: 'Errei ou não sabia', color: 'forgot' },
  { label: 'Lembrei com dificuldade', description: 'Precisei fazer esforço', color: 'hard' },
  { label: 'Lembrei', description: 'Respondi corretamente', color: 'good' },
  { label: 'Dominei', description: 'Respondi sem hesitar', color: 'easy' },
]
function cardDate(due: string) {
  const [y,m,d] = due.split('-')
  return d+'/'+m+'/'+y
}
function previewLabel(choice: GradeChoice, today: string) {
  const days = Math.round((Date.parse(choice.due)-Date.parse(today))/86400000)
  const label = days < 0 ? 'Revisão vencida' : days === 0 ? 'Hoje' : days === 1 ? 'Amanhã' : 'Em '+days+' dias'
  return label+' · '+cardDate(choice.due)
}

/** Única interface de avaliação para aula, missão, biblioteca e revisão diária. */
export function FlashcardTurn({ card, retry = false, onGrade }: { card: Card; retry?: boolean; onGrade: (grade: number) => void }) {
  const [show, setShow] = useState(false)
  const [saving, setSaving] = useState(false)
  const [preview, setPreview] = useState<GradePreview | null>(null)
  const [previewError, setPreviewError] = useState(false)
  const [attempt, setAttempt] = useState(0)
  const lock = useRef(false)
  const toast = useToast()
  useEffect(() => {
    if (!show || retry) return
    let active = true
    setPreview(null); setPreviewError(false)
    api<GradePreview>(`/flashcards/${card.id}/preview`).then(r => { if(active) setPreview(r) }).catch(() => { if(active) setPreviewError(true) })
    return () => { active = false }
  }, [card.id, show, retry, attempt])
  async function grade(g: number) {
    if (lock.current) return
    lock.current = true; setSaving(true)
    try {
      if (!retry) {
        const r = await api<{ due: string }>(`/flashcards/${card.id}/grade`, { body: { grade: g } })
        toast('Próxima revisão: '+cardDate(r.due)+(g===0?' · Este cartão volta nesta sessão.':''))
      }
      onGrade(g)
    } catch (e) { toast((e as Error).message, true) }
    finally { lock.current = false; setSaving(false) }
  }
  return <div className="stack">
    <div className="flash-instruction small">
      <strong>{retry ? 'Segunda chance' : 'Como usar o flashcard'}</strong>
      <p>{retry ? 'Tente lembrar sem consultar. Este reforço não altera a revisão já agendada nem gera nova recompensa.' : 'Responda mentalmente antes de revelar. Depois, escolha o botão que representa sua lembrança real.'}</p>
    </div>
    <div className="panel flash">
      {card.subject && <p className="tiny muted" style={{ marginBottom: 12 }}>{card.subject}</p>}
      <p className="front">{card.front}</p>
      {show && <p className="back">{card.back}</p>}
    </div>
    {!show ? <button className="btn btn-primary btn-lg btn-block" onClick={() => setShow(true)}>Mostrar resposta</button> : <>
      <p className="small" style={{fontWeight:600}}>Quanto você conseguiu lembrar?</p>
      <div className="grade-row flash-grade-row" role="group" aria-label="Avalie sua lembrança">
        {CARD_GRADES.map((g,i) => {
          const choice = preview?.choices.find(c=>c.grade===i)
          return <button key={g.color} type="button" className={'btn flash-grade '+g.color} disabled={saving} onClick={()=>grade(i)}>
            <strong>{g.label}</strong><small>{g.description}</small>
            <small>{retry ? 'Reforço local' : choice && preview ? previewLabel(choice,preview.today) : previewError ? 'Data ao salvar' : 'Calculando data…'}</small>
            {!retry && i===0 && <small>+ reforço nesta sessão</small>}
          </button>
        })}
      </div>
      {!retry && previewError && <div className="row wrap small"><span>Não foi possível consultar as datas.</span><button className="btn btn-sm" onClick={()=>setAttempt(n=>n+1)}>Tentar novamente</button></div>}
      {!retry && preview?.choices.some(c=>c.unchanged) && <p className="tiny muted">Treino antecipado: respostas positivas preservam a data existente.</p>}
    </>}
  </div>
}

export function FlashRecallSummary({ grades }: { grades: number[] }) {
  if (!grades.length) return null
  const confident = grades.filter(g=>g>=2).length
  const percent = Math.round(100*confident/grades.length)
  return <div className="stack" style={{gap:6}}>
    <div className="row spread small"><strong>Lembrança segura nesta sessão</strong><strong>{percent}%</strong></div>
    <progress className="flash-recall-meter" max={100} value={percent} aria-label="Lembrança segura nesta sessão"/>
    <p className="tiny muted">{confident} de {grades.length} cartões avaliados como Lembrei ou Dominei na primeira tentativa. Não equivale ao domínio definitivo da matéria.</p>
  </div>
}

type CardTurn = { card: Card; retry: boolean }
export function FlashcardSession({ cards, onDone }: { cards: Card[]; onDone?: () => void }) {
  const [queue, setQueue] = useState<CardTurn[]>(()=>cards.map(card=>({card,retry:false})))
  const [i, setI] = useState(0)
  const [grades,setGrades] = useState<number[]>([])
  const [reinforced,setReinforced] = useState(0)
  const [stillHard,setStillHard] = useState(0)
  function reset() { setQueue(cards.map(card=>({card,retry:false}))); setI(0); setGrades([]); setReinforced(0); setStillHard(0) }
  useEffect(() => { setQueue(cards.map(card=>({card,retry:false}))); setI(0); setGrades([]); setReinforced(0); setStillHard(0) }, [cards])
  if (!cards.length) return <div className="panel"><Empty title="Sem flashcards" action={onDone ? <button className="btn btn-primary" onClick={onDone}>Continuar</button> : undefined}>Este tópico ainda não tem cartões.</Empty></div>
  if (i >= queue.length) return <div className="panel pad-lg stack">
    <h2>Cartões revisados</h2>
    <FlashRecallSummary grades={grades}/>
    {reinforced>0 && <p className="small">{reinforced} cartão(ões) retomado(s) nesta sessão. {stillHard>0 ? stillHard+' ainda precisa(m) de reforço. ' : ''}Os erros continuam agendados para a próxima revisão.</p>}
    <div className="row wrap"><button className="btn" onClick={reset}>Revisar de novo</button>{onDone && <button className="btn btn-primary" onClick={onDone}>Continuar</button>}</div>
  </div>
  const turn = queue[i]
  function advance(g: number) {
    if (!turn.retry) {
      setGrades(prev=>[...prev,g])
      if (g===0) setQueue(prev=>[...prev,{card:turn.card,retry:true}])
    } else { setReinforced(n=>n+1); if(g<2) setStillHard(n=>n+1) }
    setI(n=>n+1)
  }
  return <div className="stack">
    <div className="row spread"><p className="tiny muted">{turn.retry ? 'Reforço de cartões errados' : 'Cartão '+(i+1)+' de '+cards.length}</p><span className="tiny muted">{grades.length}/{cards.length} avaliados</span></div>
    <FlashRecallSummary grades={grades}/>
    <FlashcardTurn key={i+'-'+turn.card.id} card={turn.card} retry={turn.retry} onGrade={advance}/>
  </div>
}
