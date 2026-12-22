import { useEffect, useMemo, useRef, useState } from 'react'
import { api, go, useApi } from '../lib'
import { ErrorBox, Meter, PageLoading, useToast } from '../components/ui'

type Block = [string, number, number]
type Paper = {
  slug: string; title: string; year: number; options: number; choices?: string[]; scoring?: string; duration_min: number
  total: number; exam: string; official: string; correction?: string; item_offset?: number
  sections: Block[]; annulled_count: number; note: string; inline_questions?: boolean
  explanations?: { commented: number; total: number; status: string; scope: string }
}
type Summary = {
  total: number; points: number; percentage: number; annulled: number
  answered: number; correct_valid: number; wrong_valid: number; blank_valid: number
  precision_valid: number; method: string
  blocks: { name: string; total: number; points: number; answered: number; annulled: number }[]
  detail: { number: number; chosen: string; answer: string; annulled: boolean; correct: boolean }[]
}
type AttemptLink = {
  id: number; slug: string; started_at: string; finished_at: string | null; result: Summary | null
}
type Catalog = { papers: Paper[]; attempts: AttemptLink[]; notice: string }
type Attempt = {
  id: number; paper: Paper; started_at: string; updated_at: string
  finished_at: string | null; responses: Record<string, string>
  flagged: number[]; result: Summary | null; answer_key?: string[]; key_url?: string
}
type Explanation = {
  available: boolean; question: number; topic?: string; theory?: string; answer?: string
  alternatives?: { letter: string; reason: string; officially_correct: boolean }[]
  annulled?: boolean; caution?: string; editorial_status?: string
  message?: string; source?: string; official_key?: string
  suggested_lessons?: { id: number; name: string; subject: string }[]; suggestion_note?: string
}
const ALL = ['A', 'B', 'C', 'D', 'E']
const choicesFor = (paper: Paper) => paper.choices || ALL.slice(0, paper.options)

function fmtTime(seconds: number) {
  const m = Math.max(0, Math.floor(seconds / 60))
  return `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}:${String(Math.max(0, seconds % 60)).padStart(2, '0')}`
}
function dateText(raw: string) {
  try { return new Date(raw).toLocaleDateString('pt-BR') } catch { return raw }
}

export function ProvasAccessPage() {
  const { data, error, loading, reload } = useApi<Catalog>('/provas-access')
  const [busy, setBusy] = useState('')
  const toast = useToast()
  async function start(slug: string) {
    setBusy(slug)
    try {
      const result = await api<{ id: number }>(`/provas-access/${slug}/start`, { body: {} })
      go('/prova-access/' + result.id)
    } catch (e) { toast((e as Error).message, true) }
    finally { setBusy('') }
  }
  if (loading && !data) return <PageLoading />
  if (error || !data) return <div className="page"><ErrorBox message={error || 'Erro ao obter as provas'} onRetry={reload} /></div>
  return <div className="page stack-lg">
    <div className="page-head">
      <div>
        <div className="small muted">Cadernos oficiais · cartão-resposta digital</div>
        <h1>Provas anteriores interativas</h1>
        <p>Caderno oficial com alternativas clicáveis no cartão-resposta, cronômetro e correção pelo gabarito definitivo.</p>
      </div>
      <a className="btn" href="#/simulados">Voltar aos simulados</a>
    </div>
    <div className="notice">
      <strong>Provas oficiais:</strong> o enunciado permanece no PDF original da banca e o Estuda digitaliza apenas o cartão-resposta.
      Cadernos ACCESS usam alternativas; Petrobras/Cebraspe usa Certo ou Errado e nota líquida.
    </div>
    <a className="btn btn-primary" href="#/questoes-access">Praticar questões oficiais avulsas</a>
    <div className="stack-lg">
      {data.papers.map(p => {
        const history = data.attempts.filter(a => a.slug === p.slug)
        const active = history.find(a => !a.finished_at)
        const best = Math.max(0, ...history.filter(a => !!a.result).map(a => a.result?.percentage || 0))
        return <section className="panel pad-lg stack" key={p.slug}>
          <div className="row spread wrap" style={{ gap: 12 }}>
            <div className="stack" style={{ gap: 6 }}>
              <h2>{p.title}</h2>
              <span className="small muted">{p.total} questões · {p.scoring === 'cebraspe' ? 'Certo ou Errado (+1/−1)' : p.options + ' alternativas'} · {p.duration_min} minutos · {p.annulled_count} anulada(s)</span>
              <span className="small muted">Comentários completos: <strong>{p.explanations?.commented || 0}/{p.total}</strong>
                {p.explanations?.commented ? ' questões revisadas' : ' aguardando análise individual do caderno'}
              </span>
            </div>
            <div className="row wrap" style={{ gap: 8 }}>
              {active && <a className="btn btn-primary" href={`#/prova-access/${active.id}`}>Continuar</a>}
              <button className="btn" disabled={busy === p.slug} onClick={() => start(p.slug)}>
                {busy === p.slug ? 'Criando…' : history.length ? 'Nova tentativa' : 'Começar prova clicável'}
              </button>
            </div>
          </div>
          <div className="row wrap" style={{ gap: 12 }}>
            <a className="small" href={p.exam} target="_blank" rel="noopener noreferrer">Abrir PDF oficial do caderno</a>
            <a className="small" href={p.official} target="_blank" rel="noopener noreferrer">Portal da banca</a>
            {p.correction && <a className="small" href={p.correction} target="_blank" rel="noopener noreferrer">Anulações e reexame</a>}
          </div>
          <p className="small muted">Blocos: {p.sections.map(x => x[0]).join(' · ')}</p>
          {history.length > 0 && <p className="small">Tentativas: {history.length}
            {history.some(x => x.result) && <> · Melhor pontuação: <strong>{best.toFixed(1)}%</strong></>}
          </p>}
          {history.filter(a => a.finished_at).slice(0, 2).map(a =>
            <a className="small" href={`#/prova-access/${a.id}`} key={a.id}>
              Revisar tentativa de {dateText(a.started_at)} — {a.result?.points}/{a.result?.total} pontos
            </a>
          )}
        </section>
      })}
    </div>
    <p className="small muted">{data.notice}</p>
  </div>
}


function OfficialQuestion({ paper, number }: { paper: Paper; number: number }) {
  const [view, setView] = useState<"question" | "page" | "previous" | "next">("question")
  const [failed, setFailed] = useState(false)
  useEffect(() => { setView("question"); setFailed(false) }, [paper.slug, number])
  const src = `/api/provas-access/${encodeURIComponent(paper.slug)}/questions/${number}/image?view=${view}&v=90`
  return <section className="panel pad stack official-question">
    <div className="row wrap spread" style={{ gap: 8 }}>
      <div>
        <h2>Questão na tela</h2>
        <p className="small muted">Recorte fiel do caderno oficial, preservando textos, imagens, tabelas e fórmulas.</p>
      </div>
      <div className="row wrap" style={{ gap: 8 }}>
        {([
          ["question", "Só a questão"], ["page", "Página completa"], ["previous", "Página anterior"], ["next", "Próxima página"]
        ] as const).map(([mode, label]) =>
          <button key={mode} type="button" className="btn btn-sm"
            aria-pressed={view === mode} disabled={view === mode}
            onClick={() => { setView(mode); setFailed(false) }}>{label}</button>
        )}
        <a className="btn btn-sm" href={paper.exam} target="_blank" rel="noopener noreferrer">PDF original</a>
      </div>
    </div>
    {!failed
      ? <div className="official-question-frame">
          <img src={src} onError={() => setFailed(true)}
            alt={`${view === "previous" ? "Página anterior à questão" : view === "next" ? "Página posterior à questão" : view === "page" ? "Página da questão" : "Questão"} ${number + (paper.item_offset || 0)} do caderno oficial ${paper.title}`} />
        </div>
      : <div className="notice">
          Não foi possível identificar ou carregar o recorte com segurança. <a href={paper.exam} target="_blank" rel="noopener noreferrer">Abrir o PDF oficial</a>
        </div>}
    <p className="tiny muted">Se a questão mencionar um texto-base, figura ou continuação, consulte as páginas completas ou vizinhas sem sair da prova.</p>
  </section>
}

export function ProvaAccessRun({ id }: { id: number }) {
  const { data, error, loading, reload } = useApi<Attempt>(`/provas-access/attempts/${id}`)
  const toast = useToast()
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [flagged, setFlagged] = useState<number[]>([])
  const [current, setCurrent] = useState(1)
  const [saving, setSaving] = useState(false)
  const [finishing, setFinishing] = useState(false)
  const [time, setTime] = useState(0)
  const [explanations, setExplanations] = useState<Record<number, Explanation>>({})
  const [explainBusy, setExplainBusy] = useState(false)
  const [explainRetry, setExplainRetry] = useState(0)
  const [explainError, setExplainError] = useState("")
  const initialized = useRef<number | null>(null)
  const answersRef = useRef<Record<string, string>>({})
  const flagsRef = useRef<number[]>([])
  const queueRef = useRef<Promise<void>>(Promise.resolve())

  useEffect(() => {
    if (!data || initialized.current === data.id) return
    initialized.current = data.id
    answersRef.current = data.responses || {}
    flagsRef.current = data.flagged || []
    setAnswers(answersRef.current)
    setFlagged(flagsRef.current)
    const firstBlank = Array.from({ length: data.paper.total }, (_, i) => i + 1).find(n => !answersRef.current[String(n)])
    setCurrent(data.finished_at ? 1 : firstBlank || 1)
  }, [data])
  useEffect(() => {
    if (!data || data.finished_at) return
    const tick = () => setTime(Math.max(0, data.paper.duration_min * 60 -
      Math.floor((Date.now() - Date.parse(data.started_at)) / 1000)))
    tick()
    const timer = window.setInterval(tick, 1000)
    return () => window.clearInterval(timer)
  }, [data?.id, data?.finished_at, data?.paper.duration_min, data?.started_at])

  const finished = Boolean(data?.finished_at)
  const marked = Object.values(answers).filter(Boolean).length
  const detail = data?.result?.detail || []
  const detailByNum = useMemo(() => Object.fromEntries(detail.map(d => [d.number, d])), [detail])
  const grade = detailByNum[current]
  const explanation = explanations[current]
  const currentBlock = data?.paper.sections.find(([_, a, z]) => current >= a && current <= z)
  function persist(nextAns: Record<string, string>, nextFlag: number[]) {
    if (finished) return
    answersRef.current = nextAns
    flagsRef.current = nextFlag
    setAnswers(nextAns)
    setFlagged(nextFlag)
    setSaving(true)
    queueRef.current = queueRef.current.catch(() => {}).then(async () => {
      await api(`/provas-access/attempts/${id}`, {
        method: 'PATCH', body: { responses: answersRef.current, flagged: flagsRef.current },
      })
    }).catch(e => toast('Falha ao salvar: ' + (e as Error).message, true))
      .finally(() => setSaving(false))
  }
  function setAnswer(letter: string) {
    const next = { ...answersRef.current }
    if (next[String(current)] === letter) delete next[String(current)]
    else next[String(current)] = letter
    persist(next, flagsRef.current)
  }
  function flag() {
    const next = flagsRef.current.includes(current)
      ? flagsRef.current.filter(x => x !== current)
      : [...flagsRef.current, current]
    persist(answersRef.current, next)
  }
  useEffect(() => {
    if (!finished || explanations[current]) { setExplainBusy(false); setExplainError(""); return }
    let cancelled = false
    setExplainBusy(true)
    setExplainError("")
    api<Explanation>(`/provas-access/attempts/${id}/explanations/${current}`)
      .then(result => { if (!cancelled) setExplanations(prev => ({ ...prev, [current]: result })) })
      .catch(e => { if (!cancelled) setExplainError((e as Error).message) })
      .finally(() => { if (!cancelled) setExplainBusy(false) })
    return () => { cancelled = true }
  }, [finished, id, current, explainRetry, explanations])
  function jumpToError() {
    const wrong = detail.filter(d => !d.correct && !d.annulled).map(d => d.number)
    const next = wrong.find(n => n > current) ?? wrong[0]
    if (next !== undefined) setCurrent(next)
  }
  async function finish() {
    if (finishing || !data || finished) return
    const left = data.paper.total - marked
    if (!window.confirm(left
      ? `Ainda restam ${left} questão(ões) sem marcação. Entregar mesmo assim?`
      : 'Entregar a prova e revelar o gabarito?')) return
    setFinishing(true)
    try {
      await queueRef.current
      await api(`/provas-access/attempts/${id}`, {
        method: 'PATCH', body: { responses: answersRef.current, flagged: flagsRef.current },
      })
      await api(`/provas-access/attempts/${id}/finish`, { body: {} })
      await reload()
      toast('Prova entregue. Gabarito e pontuação disponíveis!')
    } catch (e) { toast((e as Error).message, true) }
    finally { setFinishing(false) }
  }

  if (loading && !data) return <PageLoading />
  if (error || !data) return <div className="page"><ErrorBox message={error || 'Prova indisponível'} onRetry={reload} /></div>
  const paper = data.paper
  const options = choicesFor(paper)
  const displayNumber = (n: number) => n + (paper.item_offset || 0)

  return <div className="page stack-lg">
    <div className="page-head">
      <div>
        <div className="small muted">{paper.scoring === 'cebraspe' ? 'Petrobras · Cebraspe · Prova anterior oficial' : 'Instituto ACCESS · Prova anterior oficial'}</div>
        <h1>{paper.title}</h1>
        <p>Leia a questão diretamente na tela e marque a resposta no cartão digital.</p>
      </div>
      <a className="btn" href="#/provas-access">Todas as provas</a>
    </div>
    {finished && data.result ? <section className="panel pad-lg stack">
      <div className="row spread wrap">
        <div>
          <h2>Resultado conferido pelo gabarito</h2>
          <p><strong style={{ fontSize: '1.6rem' }}>{data.result.points}/{data.result.total}</strong>
            {' '}pontos líquidos · {data.result.percentage}% do máximo positivo</p>
        </div>
        <a className="btn" target="_blank" rel="noopener noreferrer" href={data.key_url}>Conferir gabarito original</a>
      </div>
      <p className="small muted">
        {data.result.correct_valid} acertos nas válidas · {data.result.wrong_valid} erros ·
        {' '}{data.result.blank_valid} em branco · {data.result.annulled} anuladas
        (ponto de treino automático). Precisão nas válidas: {data.result.precision_valid}%.
      </p>
      <div className="grid-2" style={{ gap: 10 }}>
        {data.result.blocks.map(b => <div className="panel pad stack" key={b.name}>
          <strong>{b.name}</strong>
          <span className="small">{b.points}/{b.total} pontos · {b.annulled} anuladas</span>
          <Meter value={b.total ? b.points / b.total : 0} />
        </div>)}
      </div>
      <p className="tiny muted">{data.result.method}. Resultado de treinamento; não é previsão de classificação.</p>
    </section> : <section className="panel pad stack">
      <div className="row spread wrap">
        <strong>{marked}/{paper.total} questões marcadas</strong>
        <strong className={time < 600 ? 'bad' : ''}>Cronômetro: {fmtTime(time)}</strong>
        <span className="small muted">{saving ? 'Salvando…' : 'Respostas salvas automaticamente'}</span>
      </div>
      <Meter value={paper.total ? marked / paper.total : 0} />
      {time === 0 && <p className="notice">Tempo recomendado encerrado. Entregue a prova para consultar a correção.</p>}
    </section>}
    <div className="access-layout">
      <OfficialQuestion paper={paper} number={current} />
      <section className="panel pad-lg stack access-card">
        <div>
          <h2>Cartão-resposta digital</h2>
          <p className="small muted">Questão {displayNumber(current)} · posição {current} de {paper.total} · {currentBlock?.[0]}</p>
        </div>
        {finished && detail.some(d => !d.correct && !d.annulled) && <button className="btn btn-sm" onClick={jumpToError}>Revisar próximo erro</button>}
        <div className="access-numbers">
          {Array.from({ length: paper.total }, (_, i) => {
            const n = i + 1, result = detailByNum[n]
            return <button type="button" key={n}
              aria-label={`Questão ${displayNumber(n)}`}
              aria-current={current === n ? 'true' : undefined}
              className={'access-num ' +
                (current === n ? 'selected ' : '') +
                (answers[String(n)] ? 'answered ' : '') +
                (flagged.includes(n) ? 'flagged ' : '') +
                (finished && result ? (result.annulled ? 'annulled ' : result.correct ? 'correct ' : 'wrong ') : '')}
              onClick={() => setCurrent(n)}>{displayNumber(n)}</button>
          })}
        </div>
        <div className="stack" style={{ gap: 10 }}>
          <div className="row spread">
            <strong>{finished ? `Resposta da questão ${displayNumber(current)}` : `Marque a resposta da questão ${displayNumber(current)}`}</strong>
            {!finished && <button className="btn btn-sm" onClick={flag}>
              {flagged.includes(current) ? 'Remover marcação' : 'Marcar para revisar'}
            </button>}
          </div>
          <div className="access-letters" role="group" aria-label="Alternativas">
            {options.map(letter => <button key={letter} type="button"
              aria-pressed={answers[String(current)] === letter}
              className={'access-letter ' + (answers[String(current)] === letter ? 'selected' : '')}
              disabled={finished} onClick={() => setAnswer(letter)}>{letter}</button>)}
          </div>
          {finished && grade && <div className={'assoc-feedback ' + (grade.correct ? 'is-good' : 'is-bad')}>
            <strong>{grade.annulled ? 'Questão anulada pela banca' : grade.correct ? 'Correta' : 'Incorreta'}</strong>
            <span className="small">Marcada: {grade.chosen || 'em branco'} · Gabarito: {grade.annulled ? 'ANULADA' : grade.answer}</span>
            {grade.annulled && <p className="small">A questão recebe ponto na nota de treinamento, independentemente da resposta.</p>}
          </div>}
          <div className="row wrap spread" style={{ gap: 8 }}>
            <button className="btn" disabled={current <= 1} onClick={() => setCurrent(n => Math.max(1, n - 1))}>Anterior</button>
            <button className="btn btn-primary" disabled={current >= paper.total}
              onClick={() => setCurrent(n => Math.min(paper.total, n + 1))}>Próxima questão</button>
          </div>
        </div>
        {!finished && <div className="stack" style={{ gap: 8 }}>
          <button className="btn btn-primary btn-lg" disabled={finishing} onClick={finish}>
            {finishing ? 'Conferindo respostas…' : 'Entregar e corrigir prova'}
          </button>
          <p className="tiny muted">Você pode sair e continuar mais tarde. O relógio considera o tempo desde o início da tentativa.</p>
        </div>}
        {finished && <div className="stack" style={{ gap: 12 }}>
          <div className="row wrap spread" style={{ gap: 8 }}>
            <h3>Entenda todas as alternativas</h3>
            {!explanation && explainBusy && <span className="small muted" role="status">Carregando explicação…</span>}
            {!explanation && explainError && <button className="btn btn-sm" onClick={() => setExplainRetry(n => n + 1)}>Tentar novamente</button>}
          </div>
          {explainError && <p className="notice bad" role="alert">{explainError}</p>}
          {explanation && !explanation.available && <div className="notice">
            {explanation.message} <a href={paper.exam} target="_blank" rel="noopener noreferrer">Caderno oficial</a>
          </div>}
          {explanation?.available && <div className="explanation-content stack-lg">
            <div className="stack">
              <span className="small muted">Questão {displayNumber(current)} · {explanation.annulled ? 'ANULADA' : 'Gabarito ' + explanation.answer}</span>
              <h3>{explanation.topic}</h3>
              <p>{explanation.theory}</p>
              {explanation.caution && <div className="notice">{explanation.caution}</div>}
            </div>
            <div className="stack" style={{ gap: 12 }}>
              {explanation.alternatives?.map(opt => <div key={opt.letter}
                className={`explanation-option ${opt.officially_correct ? 'is-correct' : ''}`}>
                <div className="row wrap spread" style={{ gap: 8, marginBottom: 8 }}>
                  <strong>Alternativa {opt.letter}</strong>
                  {opt.officially_correct && <span className="chip">Gabarito oficial</span>}
                  {grade?.chosen === opt.letter && <span className="small muted">Sua marcação</span>}
                </div>
                <p>{opt.reason}</p>
              </div>)}
            </div>
            {!!explanation.suggested_lessons?.length && <div className="stack" style={{ gap: 8 }}>
              <strong>Aulas relacionadas para reforçar esse assunto</strong>
              {explanation.suggested_lessons.map(lesson => <a className="btn"
                key={lesson.id} href={`#/topico/${lesson.id}`}>
                Estudar: {lesson.name} · {lesson.subject}
              </a>)}
              <p className="tiny muted">{explanation.suggestion_note}</p>
            </div>}
            <div className="small muted">
              {explanation.editorial_status}. <a href={paper.exam} target="_blank" rel="noopener noreferrer">
                Confira o enunciado no PDF original
              </a>.
            </div>
          </div>}
          <a className="btn" href="#/provas-access">Refazer ou escolher outra prova</a>
        </div>}
      </section>
    </div>
  </div>
}

type AccessPracticeSection={name:string;numbers:number[];answered:number[];correct:number[]}
type AccessPracticePaper=Paper&{practice_sections:AccessPracticeSection[]}
type AccessPracticeResult={correct:boolean;answer:string;comment:Explanation|null;key_url:string;notice:string}
export function AccessPracticePage(){
 const {data,error,loading,reload}=useApi<{papers:AccessPracticePaper[];total:number}>('/provas-access/practice')
 const [slug,setSlug]=useState(''),[block,setBlock]=useState(0),[onlyNew,setOnlyNew]=useState(true),[run,setRun]=useState<{paper:AccessPracticePaper;numbers:number[];section:string}|null>(null)
 if(loading&&!data)return <PageLoading/>
 if(error)return <div className="page"><ErrorBox message={error} onRetry={reload}/></div>
 if(!data)return null
 const paper=data.papers.find(p=>p.slug===slug)||data.papers[0],section=paper?.practice_sections[block]||paper?.practice_sections[0]
 if(run)return <AccessPracticeRun key={run.paper.slug+run.section} {...run} onExit={()=>{setRun(null);void reload()}}/>
 if(!paper||!section)return <div className="page">Nenhum caderno disponível.</div>
 const numbers=section.numbers.filter(n=>!onlyNew||!section.answered.includes(n))
 return <div className="page narrow stack-lg"><h1>Questões oficiais avulsas</h1><p>{data.total} questões válidas nos cadernos, excluídas as anuladas. Nem todo assunto de outros concursos está no edital de Birigui.</p><section className="panel pad-lg stack"><label className="field"><span>Caderno</span><select className="select" value={paper.slug} onChange={e=>{setSlug(e.target.value);setBlock(0)}}>{data.papers.map(p=><option key={p.slug} value={p.slug}>{p.title}</option>)}</select></label><label className="field"><span>Bloco</span><select className="select" value={block} onChange={e=>setBlock(Number(e.target.value))}>{paper.practice_sections.map((s,i)=><option key={i} value={i}>{s.name}</option>)}</select></label><p>{section.numbers.length} válidas · {section.answered.length} respondidas · {section.correct.length} corretas na última tentativa</p><label><input type="checkbox" checked={onlyNew} onChange={e=>setOnlyNew(e.target.checked)}/> Apenas inéditas nesta modalidade</label><button className="btn btn-primary" disabled={!numbers.length} onClick={()=>setRun({paper,numbers,section:section.name})}>Começar · {numbers.length} questões</button><p className="small muted">Questão exibida na tela, sem cronômetro ou obrigação de terminar. As respostas ficam separadas dos simulados e da pontuação da trilha.</p></section></div>
}
function AccessPracticeRun({paper,numbers,section,onExit}:{paper:AccessPracticePaper;numbers:number[];section:string;onExit:()=>void}){
 const [i,setI]=useState(0),[chosen,setChosen]=useState(''),[result,setResult]=useState<AccessPracticeResult|null>(null),[busy,setBusy]=useState(false),[error,setError]=useState('')
 const number=numbers[i]
 async function check(){if(!chosen||busy)return;setBusy(true);setError('');try{setResult(await api<AccessPracticeResult>('/provas-access/practice/'+paper.slug+'/'+number+'/answer',{body:{chosen}}))}catch(e){setError((e as Error).message)}finally{setBusy(false)}}
 function next(){if(i+1>=numbers.length){onExit();return}setI(i+1);setResult(null);setChosen('');setError('')}
 return <div className="page stack"><div className="row spread wrap"><div><h1>Questão {number}</h1><p className="small muted">{paper.title} · {section} · {i+1}/{numbers.length}</p></div><button className="btn btn-sm" onClick={onExit}>Voltar</button></div><OfficialQuestion paper={paper} number={number}/><section className="panel pad stack"><h2>Qual alternativa?</h2><div className="row wrap">{ALL.slice(0,paper.options).map(v=><button key={v} className="btn" disabled={busy||!!result} aria-pressed={chosen===v} onClick={()=>setChosen(v)}>{v}</button>)}</div>{!result?<button className="btn btn-primary" disabled={!chosen||busy} onClick={check}>Conferir resposta</button>:<><h3>{result.correct?'Correto!':'Resposta incorreta'} · Gabarito {result.answer}</h3>{result.comment?<><strong>{result.comment.topic}</strong><p>{result.comment.theory}</p>{result.comment.alternatives?.map(a=><p className="small" key={a.letter}><strong>{a.letter}{a.officially_correct?' ✓':''}</strong> — {a.reason}</p>)}</>:<p className="small muted">Gabarito oficial disponível. Comentário por alternativa ainda não revisado.</p>}<a className="small" href={result.key_url} target="_blank" rel="noopener noreferrer">Conferir gabarito definitivo da banca</a><p className="small muted">{result.notice}</p><button className="btn btn-primary" onClick={next}>{i+1===numbers.length?'Concluir sessão':'Próxima questão'}</button></>}{error&&<p role="alert">{error}</p>}</section></div>
}
