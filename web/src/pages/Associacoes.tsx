import { useEffect, useMemo, useRef, useState } from 'react'
import { api, queryParam, useApi } from '../lib'
import { ErrorBox, Meter, PageLoading, Spinner, useToast } from '../components/ui'

type Mode = 'ligar' | 'ordem' | 'situacao' | 'analogia'
type Activity = {
  id: string; area: string; mode: Mode; title: string; prompt: string
  left?: string[]; right?: string[]; steps?: string[]; options?: string[]
}
type Progress = { activity_id?: string; tries: number; best_score: number; last_score: number; last_at: string }
type Catalog = {
  activities: Activity[]; progress: Record<string, Progress>; total: number
  mastered: number; notice: string
}
type Feedback = {
  correct: boolean; score: number; solution: number | number[]
  explanation: string; next_tip: string; progress: Progress
}
const MODES: { id: Mode | 'todos'; label: string; explain: string }[] = [
  { id: 'todos', label: 'Tudo', explain: 'Alternar entre quatro formas de pensar' },
  { id: 'ligar', label: 'Ligar conceitos', explain: 'Toque no conceito e depois na definição correta' },
  { id: 'ordem', label: 'Montar sequência', explain: 'Escolha os passos na ordem em que seriam executados' },
  { id: 'situacao', label: 'Situações', explain: 'Aplique uma regra em um problema do cotidiano' },
  { id: 'analogia', label: 'Analogias', explain: 'Reconheça relações e transfira o conceito' },
]
const AREAS = [
  'Todas as matérias', 'Português', 'Raciocínio e Matemática',
  'Conhecimentos Gerais', 'Conhecimentos Específicos - TI',
]
const L = ['A', 'B', 'C', 'D']

export function AssociacoesPage() {
  const { data, error, loading, reload, setData } = useApi<Catalog>('/associacoes')
  const toast = useToast()
  const [area, setArea] = useState(AREAS[0])
  const areas = useMemo(()=>[AREAS[0],...Array.from(new Set((data?.activities||[]).map(a=>a.area)))],[data?.activities])
  const [unseen,setUnseen] = useState(false)
  const [sessionIds,setSessionIds] = useState<string[]|null>(null)
  const [mode, setMode] = useState<Mode | 'todos'>('todos')
  const [index, setIndex] = useState(0)
  const [selectedLeft, setSelectedLeft] = useState<number | null>(null)
  const [matched, setMatched] = useState<Record<number, number>>({})
  const [ordered, setOrdered] = useState<number[]>([])
  const [choice, setChoice] = useState<number | null>(null)
  const [feedback, setFeedback] = useState<Feedback | null>(null)
  const [busy, setBusy] = useState(false)
  const deepLinkHandled = useRef(false)
  useEffect(() => {
    if (!data || deepLinkHandled.current) return
    deepLinkHandled.current = true
    const requested = queryParam('atividade')
    const i = data.activities.findIndex(a => a.id === requested)
    if (i >= 0) setIndex(i)
  }, [data])

  const filtered = useMemo(() => (data?.activities || []).filter(a =>
    (area === AREAS[0] || a.area === area) && (mode === 'todos' || a.mode === mode) && (!unseen || sessionIds?.includes(a.id))
  ), [data?.activities, area, mode, unseen, sessionIds])
  const current = filtered[Math.min(index, Math.max(0, filtered.length - 1))]
  const completed = (data?.activities || []).filter(a =>
    (data?.progress[a.id]?.best_score || 0) >= 0.999
  ).length

  function reset() {
    setSelectedLeft(null)
    setMatched({})
    setOrdered([])
    setChoice(null)
    setFeedback(null)
  }
  function changeFilters(nextArea: string, nextMode: Mode | 'todos') {
    setArea(nextArea)
    setMode(nextMode)
    setUnseen(false)
    setSessionIds(null)
    setIndex(0)
    reset()
  }
  function goTo(next: number) {
    setIndex(next)
    reset()
  }
  function assign(right: number) {
    if (feedback || selectedLeft === null || !current) return
    // Mesmo destino não pode ser selecionado por dois conceitos.
    const changed = { ...matched }
    for (const key of Object.keys(changed)) {
      if (changed[Number(key)] === right) delete changed[Number(key)]
    }
    changed[selectedLeft] = right
    setMatched(changed)
    setSelectedLeft(null)
  }
  function addStep(step: number) {
    if (feedback) return
    setOrdered(old => old.includes(step) ? old.filter(x => x !== step) : [...old, step])
  }
  async function verify() {
    if (!current || feedback) return
    setBusy(true)
    try {
      const payload = current.mode === 'ligar'
        ? { id: current.id, answers: [0, 1, 2, 3].map(i => matched[i]) }
        : current.mode === 'ordem'
          ? { id: current.id, answers: ordered }
          : { id: current.id, choice }
      const result = await api<Feedback>('/associacoes/answer', { body: payload })
      setFeedback(result)
      setData(old => old ? {
        ...old,
        progress: { ...old.progress, [current.id]: result.progress },
        mastered: old.mastered + (result.correct && (old.progress[current.id]?.best_score || 0) < 0.999 ? 1 : 0),
      } : old)
    } catch (e) {
      toast((e as Error).message, true)
    } finally {
      setBusy(false)
    }
  }
  const ready = current?.mode === 'ligar' ? Object.keys(matched).length === 4
    : current?.mode === 'ordem' ? ordered.length === 4 : choice !== null

  if (loading && !data) return <PageLoading />
  if (error && !data) return <div className="page"><ErrorBox message={error} onRetry={reload} /></div>
  if (!data) return null
  const progress = current ? data.progress[current.id] : undefined
  const selectedMode = MODES.find(x => x.id === (current?.mode || mode))

  return (
    <div className="page stack-lg assoc-page">
      <div className="page-head">
        <div>
          <div className="small muted">Aprendizado por associação</div>
          <h1>Aprender por Associação</h1>
          <p>Conecte ideias, monte processos e resolva situações — sem depender apenas de leitura e memorização.</p>
        </div>
        <a className="btn" href="#/estudar">Voltar a Estudar</a>
      </div>
      <section className="panel pad-lg stack">
        <div className="row spread wrap">
          <div>
            <strong>{completed} de {data.total} atividades dominadas</strong>
            <p className="small muted">Suas tentativas e melhores resultados ficam salvos na conta.</p>
          </div>
          <span className="chip">4 maneiras de aprender</span>
        </div>
        <Meter value={data.total ? completed / data.total : 0} />
        <p className="tiny muted">{data.notice}</p>
        <div className="grid-2" style={{ gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))', gap: 12 }}>
          <label className="field">
            <span>Matéria</span>
            <select className="select" value={area} onChange={e => changeFilters(e.target.value, mode)}>
              {areas.map(x => <option key={x}>{x}</option>)}
            </select>
          </label>
          <label className="field">
            <span>Como quer aprender?</span>
            <select className="select" value={mode} onChange={e => changeFilters(area, e.target.value as Mode | 'todos')}>
              {MODES.map(x => <option key={x.id} value={x.id}>{x.label}</option>)}
            </select>
          </label>
        </div>
        <div className="row wrap"><button className="btn btn-sm" aria-pressed={unseen} onClick={()=>{setUnseen(!unseen);setSessionIds(unseen?null:data.activities.filter(a=>(data.progress[a.id]?.tries||0)===0).map(a=>a.id));setIndex(0);reset()}}>{unseen?"Mostrar todas":"Praticar só inéditas"}</button><span className="small muted">{filtered.length} atividades neste filtro</span></div>
        <p className="small muted">{MODES.find(x => x.id === mode)?.explain}</p>
      </section>

      {current ? <section className="panel pad-lg stack-lg" aria-live="off">
        <div className="row spread wrap" style={{ gap: 12 }}>
          <div className="stack" style={{ gap: 4 }}>
            <span className="tiny muted">{current.area} · Atividade {Math.min(index + 1, filtered.length)} de {filtered.length}</span>
            <h2>{current.title}</h2>
          </div>
          <span className="chip">{selectedMode?.label}</span>
        </div>
        <p className="assoc-prompt">{current.prompt}</p>

        {current.mode === 'ligar' && (
          <div className="assoc-match" aria-label="Ligar conceitos e definições">
            <div className="stack">
              <strong className="small">1. Escolha um conceito</strong>
              {current.left?.map((v, i) => (
                <button type="button" className={'assoc-option ' + (selectedLeft === i ? 'chosen ' : '') + (matched[i] !== undefined ? 'linked' : '')}
                  aria-pressed={selectedLeft === i} disabled={!!feedback} onClick={() => setSelectedLeft(i)} key={i}>
                  <span className="assoc-number">{i + 1}</span>{v}
                  {matched[i] !== undefined && <span className="tiny">↔ {L[matched[i]]}</span>}
                </button>
              ))}
            </div>
            <div className="stack">
              <strong className="small">2. Toque na definição correspondente</strong>
              {current.right?.map((v, i) => (
                <button type="button" className={'assoc-option ' + (Object.values(matched).includes(i) ? 'linked' : '')}
                  disabled={!!feedback || selectedLeft === null}
                  onClick={() => assign(i)} key={i}>
                  <span className="assoc-number">{L[i]}</span>{v}
                </button>
              ))}
            </div>
          </div>
        )}
        {current.mode === 'ordem' && (
          <div className="stack-lg">
            <div className="assoc-steps">
              <strong>1. Selecione os passos na ordem correta</strong>
              <div className="stack" style={{ gap: 8 }}>
                {current.steps?.map((v, i) =>
                  <button type="button" className={'assoc-option ' + (ordered.includes(i) ? 'linked' : '')}
                    disabled={!!feedback} onClick={() => addStep(i)} key={i}>
                    <span className="assoc-number">{L[i]}</span>{v}
                  </button>
                )}
              </div>
            </div>
            <div className="assoc-sequence stack">
              <strong>2. Sequência construída</strong>
              {ordered.length === 0 && <p className="small muted">Toque nos passos acima para montar o processo.</p>}
              {ordered.map((step, i) => (
                <button key={step} type="button" disabled={!!feedback}
                  className="assoc-seqitem" onClick={() => addStep(step)}>
                  <span className="assoc-number">{i + 1}</span>
                  <span>{current.steps?.[step]}</span>
                  {!feedback && <span className="tiny muted">Retirar</span>}
                </button>
              ))}
            </div>
          </div>
        )}
        {(current.mode === 'situacao' || current.mode === 'analogia') && (
          <div className="stack" role="group" aria-label="Alternativas da atividade">
            {current.options?.map((v, i) => (
              <button key={i} type="button" className={'assoc-option ' + (choice === i ? 'chosen' : '')}
                aria-pressed={choice === i} disabled={!!feedback} onClick={() => setChoice(i)}>
                <span className="assoc-number">{L[i]}</span>{v}
              </button>
            ))}
          </div>
        )}
        {feedback && (
          <div className={'assoc-feedback ' + (feedback.correct ? 'is-good' : 'is-bad')} role="status">
            <strong>{feedback.correct ? 'Você construiu a associação correta!' :
              'Boa tentativa — veja como corrigir o raciocínio.'}</strong>
            <p>{feedback.explanation}</p>
            {Array.isArray(feedback.solution) ? (
              <div className="small">
                <strong>Relação correta:</strong>
                {feedback.solution.map((idx, i) => <div key={i} style={{ marginTop: 6 }}>
                  {i + 1}. {current.mode === 'ligar'
                    ? current.left?.[i] + ' ↔ ' + current.right?.[idx]
                    : current.steps?.[idx]}
                </div>)}
              </div>
            ) : (
              <p className="small">Resposta correta: <strong>{L[feedback.solution as number]} — {current.options?.[feedback.solution as number]}</strong></p>
            )}
            <p className="small">{feedback.next_tip} · {Math.round(feedback.score * 100)}% nesta tentativa</p>
          </div>
        )}
        <div className="row wrap spread" style={{ gap: 10 }}>
          <div className="small muted">
            {progress ? `${progress.tries} tentativa(s) · melhor desempenho ${Math.round(progress.best_score * 100)}%`
              : 'Ainda não resolvida'}
          </div>
          <div className="row wrap" style={{ gap: 8 }}>
            {feedback ? (
              <>
                <button className="btn" onClick={reset}>Refazer sem consultar</button>
                <button className="btn btn-primary" onClick={() => goTo((index + 1) % filtered.length)}>Próxima atividade</button>
              </>
            ) : (
              <button className="btn btn-primary" disabled={!ready || busy} onClick={verify}>
                {busy ? <Spinner label="Corrigindo…" /> : 'Conferir associações'}
              </button>
            )}
          </div>
        </div>
      </section> : <section className="panel pad-lg"><p>Não existem atividades nesse filtro.</p>
        <button className="btn" onClick={() => changeFilters(AREAS[0], 'todos')}>Mostrar todas</button>
      </section>}
      <section className="panel pad-lg stack">
        <h2>Seu treino por matéria</h2>
        <div className="grid-2">
          {areas.slice(1).map(name => {
            const subset = data.activities.filter(a => a.area === name)
            const mastered = subset.filter(a => (data.progress[a.id]?.best_score || 0) >= 0.999).length
            return <button key={name} className="assoc-area" onClick={() => changeFilters(name, 'todos')}>
              <strong>{name}</strong>
              <span className="small muted">{mastered}/{subset.length} concluídas</span>
              <Meter value={subset.length ? mastered / subset.length : 0} />
            </button>
          })}
        </div>
      </section>
    </div>
  )
}
