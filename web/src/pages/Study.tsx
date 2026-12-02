import { matchingVisuals } from '../visual/catalog'
import { LessonVisual } from '../components/LessonVisual'
import { saveOfflineLesson, type OfflineLesson } from '../offline'
import { LessonAudio } from '../components/LessonAudio'
import { LessonToolkit, AccessChallenge, type AccessCase, type GlossaryTerm, type Comparison, type Prerequisite, type Retention } from '../components/LessonToolkit'
import { GuidedIntro, LessonText, QuickRecall, SourceReview, narratedGuide, type GuidedLesson, type LessonSourceReview } from '../components/GuidedLesson'
import { useEffect, useRef, useState, type CSSProperties } from 'react'
import { api, go, pct, plural, prefetch, queryParam, STATUS_LABEL, useApi } from '../lib'
import { Drawer, Empty, ErrorBox, Icon, Markdown, PageLoading, Spinner, useToast } from '../components/ui'
import { FlashcardSession, FlashcardTurn, FlashRecallSummary, PracticeSession, QuestionCard, type Card, type Question } from '../components/Practice'

type TopicData = {
  id: number; name: string; subject: string; subject_id: number; done: boolean; notes: string; ai: boolean
  lesson: { body: string; summary: string; minutes: number; origin: string; editorial_revision?: string; guided?: GuidedLesson | null; source_review?: LessonSourceReview | null; glossary?: GlossaryTerm[]; comparison?: Comparison | null; access_challenge?: AccessCase | null; recall_cards?: {id:number;front:string;back:string}[] } | null
  stats: { status: string; accuracy: number | null; answered: number; attempts: number; study_days: number; stable_cards: number; next_step: string; first_accuracy?: number | null; practice_events?: number; retained_questions?: number }
  n_questions: number; n_cards: number
  prerequisites?: Prerequisite[]; retention?: Retention
  related?: { id: number; name: string; reason: string }[]
  associations?: { id: string; title: string }[]
  nav: { prev: { id: number; name: string } | null; next: { id: number; name: string } | null; index?: number; total?: number }
}

// ---------------------------------------------------------------------------
// Tópico: aula, questões, flashcards e anotações
// ---------------------------------------------------------------------------
export function TopicPage({ id, userId }: { id: number; userId: number }) {
  const { data, error, loading, reload } = useApi<TopicData>(`/topics/${id}`)
  const [tab, setTab] = useState(queryParam('aba') || 'aula')
  const [tutor, setTutor] = useState(false)
  const [progress, setProgress] = useState(0)
  const [focus, setFocus] = useState(false)
  const libraryToast = useToast()
  const [savingFavorite,setSavingFavorite]=useState(false)
  async function saveForOffline(){setSavingFavorite(true);try{const l=await api<OfflineLesson>('/study/offline/'+id);saveOfflineLesson(l);libraryToast('Aula salva. Abra Biblioteca → Aulas offline.')}catch(e){libraryToast((e as Error).message,true)}finally{setSavingFavorite(false)}}
  async function bookmark(excerpt:string){setSavingFavorite(true);try{await api('/study/bookmarks',{body:{topic_id:id,excerpt}});libraryToast('Salvo na biblioteca pessoal.')}catch(e){libraryToast((e as Error).message,true)}finally{setSavingFavorite(false)}}
  const readerKey = `estuda.reader.${userId}.size`
  const positionKey = `estuda.reader.${userId}.topic.${id}`
  const [size, setSize] = useState(() => { try { const v = Number(localStorage.getItem(readerKey)); return v >= 16 && v <= 24 ? v : 18 } catch { return 18 } })
  const [resumeAt, setResumeAt] = useState(() => { try { return Math.max(0, Math.min(1, Number(localStorage.getItem(positionKey)) || 0)) } catch { return 0 } })
  const articleRef = useRef<HTMLDivElement>(null)
  function resizeReader(delta: number) {
    const next = Math.max(16, Math.min(24, size + delta))
    setSize(next)
    try { localStorage.setItem(readerKey, String(next)) } catch { /* sem armazenamento */ }
  }
  function resumeReading() {
    const article = articleRef.current
    if (!article) return
    const top = window.scrollY + article.getBoundingClientRect().top
    window.scrollTo({ top: Math.max(0, top + resumeAt * article.offsetHeight - 100), behavior: 'auto' })
    setResumeAt(0)
  }
  useEffect(() => { setTab(queryParam('aba') || 'aula') }, [id])
  useEffect(() => {
    if (tab !== 'aula' || !data?.lesson) return
    let frame = 0
    let last = 0
    let timer: ReturnType<typeof setTimeout> | undefined
    const save = () => {
      if (last <= .015) return
      try { localStorage.setItem(positionKey, String(last)) } catch { /* sem armazenamento */ }
    }
    const on = () => {
      if (frame) return
      frame = requestAnimationFrame(() => {
        frame = 0
        const article = articleRef.current
        if (!article) return
        const rect = article.getBoundingClientRect()
        last = Math.max(0, Math.min(1, (100 - rect.top) / Math.max(1, article.offsetHeight)))
        setProgress(Math.max(0, Math.min(1, (window.innerHeight - rect.top) / Math.max(1, article.offsetHeight))))
        clearTimeout(timer)
        timer = setTimeout(save, 400)
      })
    }
    window.addEventListener('scroll', on, { passive: true })
    window.addEventListener('resize', on)
    return () => { window.removeEventListener('scroll', on); window.removeEventListener('resize', on); cancelAnimationFrame(frame); clearTimeout(timer); save() }
  }, [tab, data?.lesson?.body, positionKey])

  // Pré-carrega apenas a próxima aula após o conteúdo atual estar visível.
  const nextId = data?.nav.next?.id
  useEffect(() => {
    if (tab !== 'aula' || !data?.lesson || !nextId) return
    const timer = setTimeout(() => prefetch(`/topics/${nextId}`), 900)
    return () => clearTimeout(timer)
  }, [tab, nextId, data?.lesson?.body])
  if (loading && !data) return <PageLoading />
  if (error) return <div className="page"><ErrorBox message={error} onRetry={reload} /></div>
  if (!data) return null
  const tabs: [string, string][] = [['aula', 'Aula'], ['questoes', `Questões${data.n_questions ? ` (${data.n_questions})` : ''}`], ['flashcards', `Flashcards${data.n_cards ? ` (${data.n_cards})` : ''}`], ['notas', 'Anotações']]
  return (
    <div className={`page narrow topic-page ${focus && tab === 'aula' && data.lesson ? 'reading-focus' : ''}`}>
      {tab === 'aula' && data.lesson && <div className="reading-progress" style={{ width: `${progress * 100}%` }} />}
      <a href="#/trilha" className="small" style={{ textDecoration: 'none' }}>{data.subject}{data.nav.index ? `, tópico ${data.nav.index} de ${data.nav.total}` : ''}</a>
      <h1 style={{ marginTop: 6 }}>{data.name}</h1>
      <div className="row wrap" style={{ marginTop: 10, gap: 8 }}>
        <span className={`chip ${data.stats.status === 'dominado' ? 'ok' : data.stats.status === 'reforco' ? 'bad' : data.stats.status === 'estudando' ? 'ink' : ''}`}>{STATUS_LABEL[data.stats.status]}</span>
        {data.stats.answered > 0 && <span className="chip">{pct(data.stats.accuracy)} de acerto em {data.stats.answered}</span>}
        {data.stats.first_accuracy!=null&&<span className="chip">{pct(data.stats.first_accuracy)} no primeiro contato</span>}
        {data.stats.retained_questions!=null&&<span className="chip">{data.stats.retained_questions} questões retidas em dias distintos</span>}
        {data.lesson?.origin === 'ia' && <span className="chip mark">Aula gerada por IA</span>}
        {data.lesson?.editorial_revision && <span className="sr">Conteúdo revisado editorialmente</span>}
        {data.lesson && <button className="btn btn-sm" style={{ marginLeft: 'auto' }} onClick={() => setTutor(true)}><Icon name="chat" /> Guia de dúvidas</button>}
      </div>
      {data.stats.status === 'reforco' && (
        <div className="notice bad" style={{ marginTop: 16, marginBottom: 12 }}>
          <strong>Este assunto pede reforço.</strong> Seu histórico de questões indica dificuldade.
          Releia o mecanismo passo a passo e depois refaça questões diferentes para comprovar compreensão.
          <div className="row wrap" style={{ marginTop: 10 }}>
            <button className="btn btn-sm" onClick={() => setTab('aula')}>Reestudar a aula</button>
            <button className="btn btn-sm" onClick={() => setTab('questoes')}>Praticar novamente</button>
          </div>
        </div>
      )}
      {data.stats.practice_events!=null&&<p className="small muted">Evidência: {data.stats.practice_events} combinações de questão e dia, em {data.stats.study_days} dias. Repetições no mesmo dia não aumentam esse indicador.</p>}
      {data.stats.next_step && data.stats.status !== 'dominado' && (
        <p className="small muted" style={{ marginTop: 12, marginBottom: 6 }}>
          <strong>Próximo passo:</strong> {data.stats.next_step}
        </p>
      )}
      {!focus&&<details className="panel pad stack" style={{margin:"14px 0"}} open={undefined}><summary><strong>Seu caminho de aprendizagem</strong></summary><p className="small muted">Etapas abertas, sem bloquear a aula. O domínio é confirmado por evidências em dias diferentes.</p><div className="stack" style={{marginTop:10,gap:8}}>
      {[
        {title:"1. Compreender",desc:"Leia ou ouça a aula.",done:data.done,available:!!data.lesson,action:()=>setTab("aula")},
        {title:"2. Visualizar e experimentar",desc:"Explore os recursos visuais, se disponíveis.",done:false,available:matchingVisuals(data.name).length>0,action:()=>{setTab("aula");setTimeout(()=>document.querySelector(".lesson-visual")?.scrollIntoView({behavior:"smooth",block:"center"}),100)}},
        {title:"3. Memorizar",desc:data.stats.stable_cards+" cartões consolidados em revisões.",done:data.n_cards>0&&data.stats.stable_cards>=Math.min(3,data.n_cards),available:data.n_cards>0,action:()=>setTab("flashcards")},
        {title:"4. Aplicar",desc:data.stats.answered+" questões distintas respondidas.",done:data.stats.answered>=Math.min(3,data.n_questions)&&data.n_questions>0&&(data.stats.accuracy||0)>=.75,available:data.n_questions>0,action:()=>setTab("questoes")},
        {title:"5. Consolidar",desc:data.stats.status==="dominado"?"Domínio registrado. Continue revisando.":"Comprove retenção em outro dia.",done:data.stats.status==="dominado",available:true,action:()=>go("/revisao")}
      ].map(p=><div key={p.title} className="row spread" style={{padding:"6px 0",borderBottom:"1px solid var(--line)"}}><div><strong>{p.done?"✓ ": ""}{p.title}</strong><p className="small muted">{p.desc}{!p.available?" Ainda não disponível nesta aula.":""}</p></div>{p.available&&<button className="btn btn-sm" onClick={p.action}>{p.done?"Rever":"Abrir"}</button>}</div>)}
      {data.lesson&&data.n_cards>0&&data.n_questions>0&&<a className="btn btn-primary" href={"#/missao?topico="+id}>Percorrer missão guiada</a>}</div></details>}
      <div className="topic-tabs" role="tablist">
        {tabs.map(([k, l]) => <button key={k} role="tab" aria-selected={tab === k} onClick={() => setTab(k)}>{l}</button>)}
      </div>

      {tab === 'aula' && (data.lesson ? (
        <>
          {data.lesson.summary && !data.lesson.body.slice(0, 600).includes(data.lesson.summary.slice(0, 60)) && <p className="notice" style={{ marginBottom: 28 }}>{data.lesson.summary}</p>}
          <div className="reader-tools" role="group" aria-label="Preferências de leitura">
            <div className="row" style={{ gap: 4 }}>
              <button className="btn btn-ghost btn-sm" onClick={() => resizeReader(-1)} disabled={size <= 16} aria-label="Diminuir tamanho do texto">A−</button>
              <span className="small muted" aria-live="polite">{size}px</span>
              <button className="btn btn-ghost btn-sm" onClick={() => resizeReader(1)} disabled={size >= 24} aria-label="Aumentar tamanho do texto">A+</button>
            </div>
            <button className="btn btn-sm" aria-pressed={focus} onClick={() => setFocus(v => !v)}>{focus ? 'Sair do foco' : 'Modo foco'}</button>
          </div>
          {resumeAt > .015 && !data.done && <div className="reader-resume row wrap spread"><span className="small muted">Você já começou esta aula.</span><button className="btn btn-sm" onClick={resumeReading}>Retomar leitura</button></div>}
          <LessonAudio key={id} text={data.lesson.body.includes('### 1. Comece aqui:')?data.lesson.body:[narratedGuide(data.lesson.guided),data.lesson.body].filter(Boolean).join('\n\n')}/>
          <details className="panel pad disclosure" style={{marginBottom:12}}><summary>Resumo e ferramentas de leitura</summary><div className="stack"><Markdown text={data.lesson.summary||"Resumo ainda não cadastrado."}/><div className="row wrap"><button className="btn btn-sm" disabled={savingFavorite} onClick={()=>bookmark("")}>Favoritar aula</button><button className="btn btn-sm" disabled={savingFavorite} onClick={saveForOffline}>Salvar offline</button><a className="btn btn-sm" href="#/biblioteca">Biblioteca</a><a className="btn btn-sm" href={"#/mapa?topico="+id}>Mapa de conhecimento</a>{data.n_cards>0&&data.n_questions>0&&<a className="btn btn-sm" href={"#/missao?topico="+id}>Missão guiada</a>}</div></div></details>
          <div ref={articleRef} className="reader-article" style={{ '--reading-size': `${size}px` } as CSSProperties}>
            {data.lesson.body.includes('### 1. Comece aqui:')?<>
            <LessonText key={id} body={data.lesson.body} topicId={id} userId={userId} cards={data.lesson.recall_cards}/>
              <details className="panel pad disclosure"><summary>Materiais complementares da aula</summary><div className="stack" style={{marginTop:12}}>
            <LessonToolkit key={'tools-'+id} guide={data.lesson.guided} glossary={data.lesson.glossary} comparison={data.lesson.comparison} prerequisites={data.prerequisites} retention={data.retention} onReview={()=>{setTab('flashcards');window.scrollTo({top:0})}}/>
            {data.lesson.guided&&<GuidedIntro key={id} guide={data.lesson.guided}/>} 
            <LessonVisual key={id} name={data.name}/>
            {data.lesson.source_review&&<SourceReview key={'source-'+id} review={data.lesson.source_review}/>}

              </div></details>
            </>:<>
            <LessonToolkit key={'tools-'+id} guide={data.lesson.guided} glossary={data.lesson.glossary} comparison={data.lesson.comparison} prerequisites={data.prerequisites} retention={data.retention} onReview={()=>{setTab('flashcards');window.scrollTo({top:0})}}/>
            {data.lesson.guided&&<GuidedIntro key={id} guide={data.lesson.guided}/>} 
            <LessonVisual key={id} name={data.name}/>
            {data.lesson.source_review&&<SourceReview key={'source-'+id} review={data.lesson.source_review}/>}
            <LessonText key={id} body={data.lesson.body} topicId={id} userId={userId} cards={data.lesson.recall_cards}/>

            </>}
            {data.lesson.access_challenge&&<AccessChallenge key={'access-'+id} exercise={data.lesson.access_challenge}/>}
            {!!data.lesson.recall_cards?.length&&<QuickRecall key={id} cards={data.lesson.recall_cards}/>}
          </div>
          <button className="btn btn-sm" disabled={savingFavorite} onPointerDown={e=>e.preventDefault()} onClick={()=>{const s=window.getSelection();const v=s?.toString().trim()||"";if(!v||v.length>500||!s?.anchorNode||!s.focusNode||!articleRef.current?.contains(s.anchorNode)||!articleRef.current.contains(s.focusNode)){libraryToast("Selecione um trecho de até 500 caracteres dentro da aula.",true);return}void bookmark(v)}}>Salvar trecho selecionado</button>
          <hr className="divider" />
          <div className="row wrap spread">
            {data.done ? <span className="chip ok"><Icon name="check" size={14} /> Aula concluída</span> : <span className="muted small">Terminou? Marque e vá para a prática.</span>}
            {!data.done && <DoneButton topic={data} onDone={() => { void reload(); if (nextId) prefetch(`/topics/${nextId}`); setTab(data.n_cards ? 'flashcards' : data.n_questions ? 'questoes' : 'aula'); window.scrollTo({ top: 0 }) }} />}
          </div>
          <section className="panel pad stack" style={{marginTop:20}}>
            <h3>Fixe o que aprendeu</h3>
            <div className="row wrap">
              {data.n_cards > 0 && <button className="btn" onClick={() => {setTab('flashcards'); window.scrollTo({top:0})}}>Flashcards ({data.n_cards})</button>}
              {data.n_questions > 0 && <button className="btn" onClick={() => {setTab('questoes'); window.scrollTo({top:0})}}>Questões ({data.n_questions})</button>}
              {(data.associations || []).map(a => <a className="btn" key={a.id} href={`#/associacoes?atividade=${encodeURIComponent(a.id)}`}>Associação: {a.title}</a>)}
            </div>
          </section>
          {!!data.related?.length && <section className="panel pad stack" style={{marginTop:16}}>
            <h3>Assuntos relacionados</h3>
            <p className="small muted">Conecte os conceitos antes de avançar.</p>
            {data.related.map(t => <a key={t.id} className="hub-row" style={{minHeight:54,padding:'10px 0'}} href={`#/topico/${t.id}`} onPointerEnter={()=>prefetch(`/topics/${t.id}`)}><span className="hub-copy"><strong>{t.name.split(' · ').pop()}</strong><span>{t.reason}</span></span><Icon name="chevron" size={18}/></a>)}
          </section>}
        </>
      ) : <GeneratePanel topic={data} onDone={reload} />)}

      {tab === 'questoes' && (data.n_questions ? (
        <PracticeSession key={`q${id}`} aiEnabled={data.ai} load={() => api(`/practice?topic_id=${id}&limit=10`)}
          onExit={() => setTab('aula')} />
      ) : <GeneratePanel topic={data} onDone={reload} only="questions" />)}

      {tab === 'flashcards' && (data.n_cards ? <TopicCards id={id} onDone={() => { void reload(); setTab(data.n_questions ? 'questoes' : 'aula'); window.scrollTo({top:0}) }} /> : <GeneratePanel topic={data} onDone={reload} only="flashcards" />)}

      {tab === 'notas' && <Notes topic={data} />}

      <hr className="divider" />
      <nav className="row spread wrap" aria-label="Navegação entre tópicos">
        {data.nav.prev ? <a className="btn btn-ghost" href={`#/topico/${data.nav.prev.id}`}><Icon name="back" /> Anterior</a> : <span />}
        {data.nav.next && <a className="btn" href={`#/topico/${data.nav.next.id}`} onPointerEnter={() => prefetch(`/topics/${data.nav.next!.id}`)} onFocus={() => prefetch(`/topics/${data.nav.next!.id}`)}>{data.nav.next.name.length > 40 ? 'Próximo tópico' : data.nav.next.name} <Icon name="chevron" /></a>}
      </nav>
      {tutor && data.lesson && <Tutor topic={data} aiEnabled={data.ai} onClose={() => setTutor(false)} />}
    </div>
  )
}

function DoneButton({ topic, onDone }: { topic: TopicData; onDone: () => void }) {
  const [busy, setBusy] = useState(false)
  const toast = useToast()
  async function go_() {
    setBusy(true)
    try { await api(`/topics/${topic.id}/done`, { body: {} }); toast('Aula concluída. Hora de praticar.'); onDone() }
    catch (e) { toast((e as Error).message, true) } finally { setBusy(false) }
  }
  return <button className="btn btn-primary" onClick={go_} disabled={busy}>{topic.n_cards ? 'Concluir e memorizar' : topic.n_questions ? 'Concluir e praticar' : 'Concluir aula'}</button>
}

function GeneratePanel({ topic, onDone, only }: { topic: TopicData; onDone: () => void; only?: 'questions' | 'flashcards' }) {
  const [busy, setBusy] = useState('')
  const toast = useToast()
  const parts = only ? [only] : ['lesson', 'questions', 'flashcards']
  async function generate() {
    try {
      if (parts.includes('lesson')) { setBusy('Escrevendo a aula…'); await api(`/topics/${topic.id}/generate`, { body: { parts: ['lesson'] } }) }
      if (parts.includes('questions')) { setBusy('Criando questões no estilo da banca…'); await api(`/topics/${topic.id}/generate`, { body: { parts: ['questions'] } }) }
      if (parts.includes('flashcards')) { setBusy('Montando flashcards…'); await api(`/topics/${topic.id}/generate`, { body: { parts: ['flashcards'] } }) }
      toast('Conteúdo pronto.')
      onDone()
    } catch (e) { toast((e as Error).message, true) } finally { setBusy('') }
  }
  const what = only === 'questions' ? 'questões' : only === 'flashcards' ? 'flashcards' : 'a aula'
  if (!topic.ai) {
    return <div className="panel"><Empty title={`Ainda não há ${what} deste tópico`}>Quando a IA estiver configurada no servidor, o conteúdo é gerado aqui com um clique. Enquanto isso, o administrador pode escrever ou importar.</Empty></div>
  }
  return (
    <div className="panel pad-lg stack">
      <h2>{only ? `Este tópico ainda não tem ${what}` : 'Esta aula ainda não foi escrita'}</h2>
      <p className="muted">{only ? `A IA cria ${what} a partir da aula, no estilo da banca do seu concurso.` : 'A IA escreve uma aula didática deste tópico do edital, com exemplos, pegadinhas da banca, questões e flashcards. Leva cerca de um minuto.'}</p>
      {busy ? <Spinner label={busy} /> : <button className="btn btn-primary btn-lg" onClick={generate}><Icon name="spark" /> Gerar {only ? what : 'aula, questões e flashcards'}</button>}
      <p className="tiny muted">Conteúdo gerado por IA pode conter erros. Na dúvida, confira na lei ou no material oficial.</p>
    </div>
  )
}

function TopicCards({ id, onDone }: { id: number; onDone?: () => void }) {
  const { data, error, reload } = useApi<{ cards: Card[] }>(`/topics/${id}/flashcards`)
  if (error) return <ErrorBox message={error} onRetry={reload} />
  if (!data) return <Spinner />
  return <FlashcardSession cards={data.cards} onDone={onDone} />
}

function Notes({ topic }: { topic: TopicData }) {
  const [text, setText] = useState(topic.notes)
  const [state, setState] = useState<'idle' | 'saving' | 'saved'>('idle')
  const timer = useRef<number | undefined>(undefined)
  function change(v: string) {
    setText(v); setState('saving')
    window.clearTimeout(timer.current)
    timer.current = window.setTimeout(async () => {
      try { await api(`/topics/${topic.id}/notes`, { body: { notes: v } }); setState('saved') } catch { setState('idle') }
    }, 700)
  }
  return (
    <div className="stack">
      <p className="muted small">Explique com suas palavras, anote dúvidas e o que errou. Salva sozinho.</p>
      <textarea className="textarea" style={{ minHeight: 320 }} value={text} onChange={e => change(e.target.value)} placeholder="O que é mais importante neste tópico?" aria-label="Anotações" />
      <p className="tiny muted">{state === 'saving' ? 'Salvando…' : state === 'saved' ? 'Salvo.' : ''}</p>
    </div>
  )
}

function Tutor({ topic, aiEnabled, onClose }: { topic: TopicData; aiEnabled: boolean; onClose: () => void }) {
  const [msgs, setMsgs] = useState<{ me: boolean; text: string }[]>([])
  const [q, setQ] = useState('')
  const [mode, setMode] = useState('passo_a_passo')
  const [useAI, setUseAI] = useState(false)
  const [personalize,setPersonalize]=useState(true)
  const [busy, setBusy] = useState(false)
  const end = useRef<HTMLDivElement>(null)
  const modes: [string, string][] = [
    ['do_zero', 'Do zero'], ['passo_a_passo', 'Por dentro'],
    ['exemplo', 'Exemplos'], ['comparar', 'Comparar'],
    ['exercicio', 'Exercício guiado'],
  ]
  useEffect(() => { end.current?.scrollIntoView({ behavior: 'smooth' }) }, [msgs, busy])
  async function send(value?: string) {
    const text = (value ?? q).trim()
    if (!text || busy) return
    const history = msgs.slice(-4).map(m => ({ role: m.me ? 'user' : 'assistant', text: m.text }))
    setMsgs(m => [...m, { me: true, text }]); setQ(''); setBusy(true)
    try {
      const r = await api<{ answer: string }>('/tutor', {
        body: { topic_id: topic.id, question: text, mode, history, use_ai: useAI, personalize },
      })
      setMsgs(m => [...m, { me: false, text: r.answer }])
    } catch (e) {
      setMsgs(m => [...m, { me: false, text: (e as Error).message }])
    } finally {
      setBusy(false)
    }
  }
  return (
    <Drawer title="Professor do Estuda" onClose={onClose} footer={
      <form className="row" onSubmit={e => { e.preventDefault(); send() }}>
        <input className="input" autoFocus value={q} onChange={e => setQ(e.target.value)}
          placeholder="Qual parte ficou confusa?" aria-label="Sua dúvida" />
        <button className="btn btn-primary" disabled={busy || !q.trim()}>Enviar</button>
      </form>}>
      <div className="stack">
        <p className="muted small">Escolha como estudar <strong>{topic.name}</strong>. A consulta gratuita recupera material cadastrado; a IA produz explicações novas quando habilitada.</p>
        <div className="row wrap" role="group" aria-label="Fonte das explicações" style={{ gap: 8 }}>
          <button className="btn btn-sm" aria-pressed={!useAI} onClick={() => setUseAI(false)}>
            Material cadastrado (grátis)
          </button>
          {aiEnabled && <button className="btn btn-sm" aria-pressed={useAI} onClick={() => setUseAI(true)}>
            Professor com IA (usa créditos)
          </button>}
        </div>
        <label className="row small"><input type="checkbox" checked={personalize} onChange={e=>setPersonalize(e.target.checked)}/> Adaptar explicação ao meu desempenho neste assunto</label>
        <div className="row wrap" role="group" aria-label="Profundidade da explicação">
          {modes.map(([id, label]) => <button key={id} className="btn btn-sm"
            aria-pressed={mode === id} onClick={() => setMode(id)}
            style={mode === id ? { fontWeight: 700, textDecoration: 'underline' } : undefined}>{label}</button>)}
        </div>
        {!msgs.length && <div className="row wrap">
          <button className="btn btn-sm btn-ghost" onClick={() => send('Explique os conceitos e suas partes desde o início, sem pressupor conhecimentos.')}>Explique os fundamentos</button>
          <button className="btn btn-sm btn-ghost" onClick={() => send('Mostre um caso resolvido passo a passo e as principais exceções.')}>Exemplo resolvido</button>
        </div>}
        {msgs.map((m, i) => <div key={i} className={`bubble-chat ${m.me ? 'me' : ''}`}>
          {m.me ? m.text : <Markdown text={m.text} className="lesson small" />}
        </div>)}
        {busy && <Spinner label="Elaborando explicação…" />}
        <div ref={end} />
      </div>
    </Drawer>
  )
}

// ---------------------------------------------------------------------------
// Banco de questões
// ---------------------------------------------------------------------------
type Filters = { access_practice?:boolean; subjects: { id: number; name: string; topics: { id: number; name: string }[] }[]; bancas: string[] }

export function QuestionsPage({ aiEnabled }: { aiEnabled: boolean }) {
  const { data: f } = useApi<Filters>('/filters')
  const [mode, setMode] = useState('inteligente')
  const [stage,setStage]=useState('basica')
  const [subject, setSubject] = useState(()=>queryParam('materia')||'')
  const [topic, setTopic] = useState('')
  const [banca, setBanca] = useState('')
  const [origin, setOrigin] = useState('')
  const [n, setN] = useState(10)
  const [run, setRun] = useState(0)
  const topics = f?.subjects.find(s => String(s.id) === subject)?.topics || []
  const params = new URLSearchParams({ mode, limit: String(n) })
  if(mode==='progressivo')params.set('stage',stage)
  if (topic) params.set('topic_id', topic)
  else if (subject) params.set('subject_id', subject)
  if (banca) params.set('banca', banca)
  if (origin) params.set('origin', origin)
  const countParams=new URLSearchParams(params);countParams.delete('mode');countParams.delete('limit');countParams.delete('stage')
  const notebook=useApi<{total:number;pending:number;recovered:number;recurrent:number;topics:{topic_id:number;topic:string;subject:string;total:number;pending:number;recovered:number;recurrent:number;mistakes:number}[]}>(!run?'/practice/error-notebook':null)
  function notebookPractice(nextMode:string,topicId?:number){
    const found=topicId?notebook.data?.topics.find(t=>t.topic_id===topicId):undefined
    const sid=found?f?.subjects.find(s=>s.name===found.subject)?.id:undefined
    setSubject(sid?String(sid):'');setTopic(topicId?String(topicId):'');setBanca('');setOrigin('');setMode(nextMode);setRun(Date.now())
  }
  const coverage=useApi<{total:number;without_lesson:number;without_guide:number;without_questions:number;few_questions:number;without_cards:number;topics:{topic_id:number;topic:string;subject:string;subject_id:number;lesson:boolean;guided:boolean;questions:number;official:number;cards:number}[]}>(!run?'/practice/coverage':null)
  const counts=useApi<{total:number;new:number;answered:number;wrong:number}>(!run?'/practice/counts?'+countParams.toString():null)
  return (
    <div className="page narrow">
      <div className="page-head"><div><h1>Questões</h1><p>Monte uma lista e resolva com correção na hora.</p></div><div className="row wrap"><a className="btn" href="#/simulados">Simulados</a><a className="btn" href="#/praticar">Mais ferramentas</a></div></div>
      {!run&&f?.access_practice&&<section className="panel pad stack" style={{marginBottom:16}}><strong>Questões reais ACCESS, avulsas</strong><p className="small muted">Escolha prova e bloco, responda uma por vez e receba correção imediatamente.</p><div className="row wrap"><a className="btn" href="#/questoes-access">Questões oficiais</a><a className="btn" href="#/provas-access">Provas anteriores</a></div></section>}
      {!run&&coverage.data&&<details className="panel pad disclosure" style={{marginBottom:16}}><summary>Cobertura do conteúdo</summary><div className="stack" style={{marginTop:12}}>
        <p className="small muted">Inventário do edital ativo. Quantidade de material não comprova qualidade nem domínio.</p>
        <div className="grid-2">{[["Assuntos",coverage.data.total],["Sem aula",coverage.data.without_lesson],["Sem guia",coverage.data.without_guide],["Sem questões",coverage.data.without_questions],["Com 1 a 4 questões",coverage.data.few_questions],["Sem flashcards",coverage.data.without_cards]].map(([label,value])=><div key={label}><span className="small muted">{label}</span><h3>{value}</h3></div>)}</div>
        <details><summary>Ver lacunas por assunto</summary><div className="stack" style={{marginTop:12}}>
          {coverage.data.topics.filter(t=>!t.lesson||!t.guided||t.questions<5||!t.cards).map(t=><div key={t.topic_id} className="panel pad stack"><strong>{t.topic}</strong><p className="small muted">{t.subject} · {t.lesson?'Aula disponível':'Sem aula'} · {t.guided?'Com guia':'Sem guia'} · {t.questions} questões ({t.official} oficiais) · {t.cards} cartões</p><div className="row wrap">{t.lesson&&<a className="btn btn-sm" href={'#/topico/'+t.topic_id}>Estudar</a>}{t.questions>0&&<button className="btn btn-sm" onClick={()=>{setSubject(String(t.subject_id));setTopic(String(t.topic_id));setOrigin('');setBanca('');setMode('inteligente');setRun(Date.now())}}>Praticar</button>}</div></div>)}
          {!coverage.data.topics.some(t=>!t.lesson||!t.guided||t.questions<5||!t.cards)&&<p className="small muted">Nenhuma lacuna quantitativa nesses critérios.</p>}
        </div></details>
      </div></details>}
      {!run&&coverage.error&&<p className="small muted">Não foi possível consultar a cobertura do conteúdo.</p>}
      {!run&&notebook.data&&<details className="panel pad disclosure" style={{marginBottom:16}}><summary>Caderno de erros · {notebook.data.pending} pendentes</summary><div className="stack" style={{marginTop:12}}>
        <p className="small muted">Histórico das questões individuais do edital ativo. Um acerto posterior mantém a questão no histórico, mas não comprova domínio definitivo.</p>
        <div className="grid-2">{[["Pendentes",notebook.data.pending],["Recuperadas",notebook.data.recovered],["Erros recorrentes",notebook.data.recurrent],["Já errei",notebook.data.total]].map(([label,value])=><div key={label}><span className="small muted">{label}</span><h3>{value}</h3></div>)}</div>
        <div className="row wrap">
          <button className="btn btn-primary" disabled={!notebook.data.pending} onClick={()=>notebookPractice('erradas')}>Reforçar pendentes</button>
          <button className="btn" disabled={!notebook.data.recurrent} onClick={()=>notebookPractice('recorrentes')}>Erros recorrentes</button>
          <button className="btn" disabled={!notebook.data.total} onClick={()=>notebookPractice('historico_erros')}>Revisar histórico</button>
        </div>
        {!!notebook.data.topics.length&&<details><summary>Diagnóstico por assunto · {notebook.data.topics.length}</summary><div className="stack" style={{marginTop:12}}>{notebook.data.topics.map(t=><div key={t.topic_id} className="panel pad stack"><strong>{t.topic}</strong><p className="small muted">{t.pending} pendentes · {t.recovered} recuperadas · {t.mistakes} erros registrados</p><div className="row wrap"><a href={'#/topico/'+t.topic_id} className="btn btn-sm">Reestudar aula</a><button className="btn btn-sm" onClick={()=>notebookPractice(t.pending?'erradas':'historico_erros',t.topic_id)}>Praticar assunto</button></div></div>)}</div></details>}
      </div></details>}
      {!run&&notebook.error&&<p className="small muted">Não foi possível consultar o caderno de erros.</p>}
      {!run ? (
        <div className="panel pad-lg stack-lg">
          {counts.data&&<section className="panel pad stack" aria-label="Banco de questões dos filtros selecionados"><div className="eyebrow">Prática individual · filtros atuais</div><div className="grid-2" style={{gridTemplateColumns:"1fr 1fr",gap:12}}>{[["Disponíveis",counts.data.total],["Inéditas",counts.data.new],["Respondidas",counts.data.answered],["Última resposta errada",counts.data.wrong]].map(([label,n])=><div key={label}><span className="small muted">{label}</span><h2>{Number(n).toLocaleString("pt-BR")}</h2></div>)}</div><p className="tiny muted">Contagem de questões distintas, sem provas em PDF; o modo progressivo pode restringir a lista.</p></section>}
          {counts.error&&<p className="small muted">Não foi possível consultar as contagens agora.</p>}
          <div className="field"><span>Quais questões?</span>
            <div className="seg" role="group" aria-label="Modo">
              {[['inteligente', 'Prioridade'], ['progressivo','Progressivo'], ['novas', 'Inéditas'], ['erradas', 'Que errei'], ['historico_erros','Histórico de erros'], ['recorrentes','Recorrentes'], ['favoritas','Favoritas'], ['anotadas','Com anotações'], ['todas', 'Qualquer']].map(([v, l]) => <button key={v} aria-pressed={mode === v} onClick={() => setMode(v)}>{l}</button>)}
            </div>
            {mode==='progressivo'&&<label className="field"><span>Dificuldade</span><select className="select" value={stage} onChange={e=>setStage(e.target.value)}><option value="basica">Básica</option><option value="intermediaria">Intermediária</option><option value="avancada">Avançada</option></select></label>}
            <small>{mode==='progressivo'?'Níveis baseados no acerto de pelo menos 10 outros alunos. Questões sem amostra aparecem identificadas, sem classificação presumida.':mode === 'inteligente' ? 'Revisões vencidas e erros primeiro; depois questões inéditas, priorizando assuntos frágeis.' : mode === 'erradas' ? 'Só as questões cuja última resposta foi errada.' : mode === 'historico_erros' ? 'Todas que você errou ao menos uma vez, incluindo recuperadas.' : mode === 'recorrentes' ? 'Questões com dois ou mais erros registrados.' : mode === 'favoritas' ? 'Questões que você favoritou.' : mode === 'anotadas' ? 'Questões com uma anotação pessoal salva.' : mode === 'novas' ? 'Só questões que você nunca respondeu.' : 'Sorteio entre todas.'}</small>
          </div>
          <div className="grid-2" style={{ gridTemplateColumns: '1fr 1fr', gap: 16 }}>
            <label className="field"><span>Matéria</span>
              <select className="select" value={subject} onChange={e => { setSubject(e.target.value); setTopic('') }}>
                <option value="">Todas do meu edital</option>
                {f?.subjects.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
              </select>
            </label>
            <label className="field"><span>Tópico</span>
              <select className="select" value={topic} onChange={e => setTopic(e.target.value)} disabled={!subject}>
                <option value="">Todos</option>
                {topics.map(t => <option key={t.id} value={t.id}>{t.name}</option>)}
              </select>
            </label>
            <label className="field"><span>Banca</span>
              <select className="select" value={banca} onChange={e => setBanca(e.target.value)}>
                <option value="">Qualquer</option>
                {f?.bancas.map(b => <option key={b}>{b}</option>)}
              </select>
            </label>
            <label className="field"><span>Origem</span>
              <select className="select" value={origin} onChange={e => setOrigin(e.target.value)}>
                <option value="">Qualquer</option><option value="oficial">Provas oficiais</option><option value="autoral">Autorais</option><option value="ia">Geradas por IA</option>
              </select>
            </label>
          </div>
          <div className="field"><span>Quantidade</span>
            <div className="seg" role="group" aria-label="Quantidade">{[5, 10, 20, 30, 50, 60].map(v => <button key={v} aria-pressed={n === v} onClick={() => setN(v)}>{v}</button>)}</div>
          </div>
          <button className="btn btn-primary btn-lg" onClick={() => setRun(Date.now())}>Começar</button>
        </div>
      ) : (
        <PracticeSession key={run} aiEnabled={aiEnabled} load={() => api(`/practice?${params}`)} onExit={() => setRun(0)} />
      )}
    </div>
  )
}

// ---------------------------------------------------------------------------
// Revisão espaçada do dia
// ---------------------------------------------------------------------------
type ReviewItem = { type: 'q'; question: Question } | { type: 'f'; card: Card }

type CardSubject = { id: number; name: string; total: number; new: number; due: number }
export function FlashcardLibrary() {
  const { data, loading, error, reload } = useApi<{ subjects: CardSubject[]; total: number; new: number; due: number }>('/flashcards/library')
  const [subject, setSubject] = useState(0)
  const [mode, setMode] = useState('all')
  const [limit, setLimit] = useState(20)
  const [cards, setCards] = useState<Card[] | null>(null)
  const [busy, setBusy] = useState(false)
  const toast = useToast()
  async function start() {
    setBusy(true)
    try {
      const result = await api<{cards: Card[]}>(`/flashcards/session?subject_id=${subject}&mode=${mode}&limit=${limit}`)
      if (!result.cards.length) { toast('Nenhum cartão neste filtro. Escolha outra opção.'); await reload(); return }
      setCards(result.cards)
    } catch (e) { toast((e as Error).message, true) }
    finally { setBusy(false) }
  }
  function end() { setCards(null); reload() }
  if (cards) return <div className="page narrow stack-lg">
    <div className="row spread wrap"><h1>Flashcards</h1><button className="btn btn-sm" onClick={end}>Encerrar sessão</button></div>
    <FlashcardSession cards={cards} onDone={end} />
  </div>
  if (loading && !data) return <PageLoading />
  if (error || !data) return <div className="page narrow"><ErrorBox message={error || 'Biblioteca indisponível'} onRetry={reload}/></div>
  const counts = data.subjects.find(s => s.id === subject) || data
  return <div className="page narrow stack-lg">
    <header className="page-head"><div><div className="eyebrow">Revisão ativa</div><h1>Biblioteca de flashcards</h1><p>Estude a qualquer hora, mesmo sem revisão pendente.</p></div><a className="btn btn-sm" href="#/revisao">Revisão de hoje</a></header>
    <div className="flash-overview panel pad">
      <div><span className="small muted">Disponíveis</span><strong>{data.total}</strong></div>
      <div><span className="small muted">Inéditos</span><strong>{data.new}</strong></div>
      <div><span className="small muted">Para revisar</span><strong>{data.due}</strong></div>
    </div>
    <section className="panel pad-lg stack-lg">
      <label className="field"><span>Matéria</span><select className="select" value={subject} onChange={e => setSubject(Number(e.target.value))}><option value={0}>Todas as matérias ({data.total})</option>{data.subjects.map(s => <option key={s.id} value={s.id}>{s.name} ({s.total})</option>)}</select></label>
      <div><div className="small muted" style={{marginBottom:8}}>Quais cartões?</div><div className="seg" role="group" aria-label="Tipo de cartão">{[['all', 'Todos'], ['new', 'Inéditos'], ['due', 'Para revisar']].map(([v,l]) => <button key={v} aria-pressed={mode===v} onClick={()=>setMode(v)}>{l}</button>)}</div></div>
      <div><div className="small muted" style={{marginBottom:8}}>Quantidade por sessão</div><div className="seg" role="group" aria-label="Quantidade">{[10,20,30,50].map(n=><button key={n} aria-pressed={limit===n} onClick={()=>setLimit(n)}>{n}</button>)}</div></div>
      <p className="small muted">{mode === 'new' ? counts.new : mode === 'due' ? counts.due : counts.total} cartões disponíveis neste filtro. Suas respostas alimentam a repetição espaçada.</p>
      <button className="btn btn-primary btn-lg btn-block" disabled={busy || !(mode === 'new' ? counts.new : mode === 'due' ? counts.due : counts.total)} onClick={start}>{busy ? 'Preparando…' : 'Começar flashcards'}</button>
    </section>
  </div>
}

export function ReviewPage({ aiEnabled }: { aiEnabled: boolean }) {
  const { data, error, loading, reload } = useApi<{ items: ReviewItem[] }>('/review')
  if (loading && !data) return <PageLoading />
  if (error) return <div className="page"><ErrorBox message={error} onRetry={reload} /></div>
  if (!data) return null
  return <ReviewRun items={data.items} aiEnabled={aiEnabled}/>
}

function ReviewRun({ items, aiEnabled }: {items: ReviewItem[]; aiEnabled: boolean}) {
  const [queue,setQueue] = useState(()=>items.map(item=>({item,retry:false})))
  const [i, setI] = useState(0)
  const [answered, setAnswered] = useState(false)
  const [grades,setGrades] = useState<number[]>([])
  const [reinforced,setReinforced] = useState(0)
  const [stillHard,setStillHard] = useState(0)
  if (!queue.length || i >= queue.length) return <div className="page narrow stack-lg">
    <div className="panel"><Empty title={items.length ? 'Revisão concluída' : 'Nada para revisar hoje'} action={<div className="row wrap" style={{justifyContent:'center'}}><a className="btn btn-primary" href="#/flashcards">Estudar flashcards</a><a className="btn" href="#/hoje">Voltar ao início</a></div>}>
      {items.length ? `Você revisou ${plural(items.length, 'item', 'itens')}.` : 'Questões que você responde e aulas que conclui entram aqui nos dias certos para fixar o conteúdo.'}
    </Empty></div>
    {grades.length>0 && <div className="panel pad stack"><FlashRecallSummary grades={grades}/>{reinforced>0 && <p className="small">{reinforced} cartão(ões) retomado(s). {stillHard>0 ? stillHard+' ainda precisa(m) de reforço. ' : ''}A próxima revisão dos erros permanece agendada.</p>}</div>}
  </div>
  const {item:it,retry}=queue[i]
  const next=()=>{setI(n=>n+1);setAnswered(false)}
  function grade(g:number) {
    if (!retry) {
      setGrades(prev=>[...prev,g])
      if(g===0) setQueue(prev=>[...prev,{item:it,retry:true}])
    } else {setReinforced(n=>n+1);if(g<2)setStillHard(n=>n+1)}
    next()
  }
  return <div className="page narrow stack">
    <div className="page-head"><div><h1>Revisão de hoje</h1><p>{retry ? 'Reforço de cartões errados' : (i+1)+' de '+items.length}</p></div><a className="btn btn-sm" href="#/flashcards">Biblioteca de flashcards</a></div>
    <div className="progress-steps">{items.map((_,k)=><i key={k} className={k<i?'ok':k===i?'now':''}/>)}</div>
    <FlashRecallSummary grades={grades}/>
    {it.type==='q' ? <div className="panel pad-lg">
      <QuestionCard key={i+'-'+it.question.id} q={it.question} aiEnabled={aiEnabled} context="revisao" onAnswered={()=>setAnswered(true)}/>
      {answered&&<div className="row" style={{justifyContent:'flex-end',marginTop:16}}><button className="btn btn-primary" autoFocus onClick={next}>Continuar</button></div>}
    </div> : <FlashcardTurn key={i+'-'+it.card.id} card={it.card} retry={retry} onGrade={grade}/>}
    <p style={{marginTop:16}}><button className="link-btn small" onClick={()=>go('/hoje')}>Parar por aqui</button></p>
  </div>
}
