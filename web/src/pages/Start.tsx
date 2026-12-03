import { WalletPanel } from './Learning'
import { useEffect, useState, type FormEvent } from 'react'
import { api, fmtDate, fmtMinutes, go, pct, plural, setToken, useApi } from '../lib'
import { Empty, ErrorBox, Icon, Meter, PageLoading, Spinner, useToast } from '../components/ui'
import type { Me } from '../App'

// ---------------------------------------------------------------------------
// Entrar / criar conta
// ---------------------------------------------------------------------------
export function AuthPage({ onLogin, config }: { onLogin: () => void; config: { has_users: boolean; signup: boolean } | null }) {
  const [mode, setMode] = useState<'login' | 'signup'>(config && !config.has_users ? 'signup' : 'login')
  const [form, setForm] = useState({ name: '', email: '', password: '' })
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  useEffect(() => { if (config && !config.has_users) setMode('signup') }, [config])

  async function submit(e: FormEvent) {
    e.preventDefault()
    setBusy(true); setError('')
    try {
      const r = await api<{ token: string }>(mode === 'login' ? '/auth/login' : '/auth/register', { body: form })
      setToken(r.token)
      onLogin()
    } catch (err) { setError((err as Error).message) } finally { setBusy(false) }
  }
  const first = config && !config.has_users
  return (
    <div className="auth">
      <section className="auth-art">
        <div className="brand" style={{ color: '#fff', padding: 0 }}><span className="brand-mark" style={{ borderColor: '#fff' }} />Estuda</div>
        <div>
          <h1>Do edital à aprovação, um dia de cada vez.</h1>
          <p style={{ marginTop: 16, maxWidth: '44ch', opacity: .85, fontSize: '1.05rem' }}>
            Escolha o concurso e receba a trilha pronta: aulas, questões, flashcards e simulados com provas anteriores.
          </p>
          <div className="sheet-art" aria-hidden="true">
            {'f.m...f.f...m.f.f.....f.m.f'.split('').map((c, i) => <i key={i} className={c === '.' ? '' : c} />)}
          </div>
        </div>
        <p className="small" style={{ opacity: .7 }}>Seu progresso fica salvo na sua conta.</p>
      </section>
      <section className="auth-form">
        <form onSubmit={submit} className="stack">
          <h2>{first ? 'Crie a conta de administrador' : mode === 'login' ? 'Entrar' : 'Criar conta'}</h2>
          {first && <p className="muted small">É o primeiro acesso: esta conta poderá cadastrar concursos, importar editais e provas.</p>}
          {mode === 'signup' && (
            <label className="field"><span>Seu nome</span><input className="input" required autoComplete="name" value={form.name} onChange={e => setForm({ ...form, name: e.target.value })} /></label>
          )}
          <label className="field"><span>E-mail</span><input className="input" type="email" required autoComplete="email" value={form.email} onChange={e => setForm({ ...form, email: e.target.value })} /></label>
          <label className="field"><span>Senha</span><input className="input" type="password" required minLength={mode === 'signup' ? 8 : 1} autoComplete={mode === 'login' ? 'current-password' : 'new-password'} value={form.password} onChange={e => setForm({ ...form, password: e.target.value })} />{mode === 'signup' && <small>Pelo menos 8 caracteres.</small>}</label>
          {error && <ErrorBox message={error} />}
          <button className="btn btn-primary btn-lg btn-block" disabled={busy}>{busy ? 'Aguarde…' : mode === 'login' ? 'Entrar' : 'Criar conta'}</button>
          {!first && (config?.signup ?? true) && (
            <p className="small muted" style={{ textAlign: 'center' }}>
              {mode === 'login' ? 'Ainda não tem conta? ' : 'Já tem conta? '}
              <button type="button" className="link-btn" onClick={() => { setMode(mode === 'login' ? 'signup' : 'login'); setError('') }}>
                {mode === 'login' ? 'Criar conta' : 'Entrar'}
              </button>
            </p>
          )}
        </form>
      </section>
    </div>
  )
}

// ---------------------------------------------------------------------------
// Escolher concurso e cargo
// ---------------------------------------------------------------------------
type Role = { id: number; name: string; level: string; exam_date: string | null; org: string; exam: string; banca: string; year: number | null; n_topics: number; n_lessons: number; subjects: string[]; description: string; preparatory?: number }

export function ChooseExam({ me, onDone }: { me: Me; onDone: () => void }) {
  const [q, setQ] = useState('')
  const [term, setTerm] = useState('')
  const { data, error, loading, reload } = useApi<{ roles: Role[] }>(`/catalog?q=${encodeURIComponent(term)}`)
  const [picked, setPicked] = useState<Role | null>(null)
  const [date, setDate] = useState('')
  const [minutes, setMinutes] = useState(90)
  const [busy, setBusy] = useState(false)
  const toast = useToast()
  useEffect(() => { const t = setTimeout(() => setTerm(q), 250); return () => clearTimeout(t) }, [q])

  async function confirm() {
    if (!picked) return
    setBusy(true)
    try {
      await api('/enrollments', { body: { role_id: picked.id, exam_date: date || null, minutes_per_day: minutes } })
      toast(`Trilha de ${picked.name} pronta.`)
      onDone()
      go('/hoje')
    } catch (e) { toast((e as Error).message, true) } finally { setBusy(false) }
  }

  if (picked) {
    return (
      <div className="page narrow stack-lg">
        <button className="btn btn-ghost btn-sm" onClick={() => setPicked(null)}><Icon name="back" /> Trocar cargo</button>
        <div>
          <p className="muted">{picked.org}{picked.banca ? `, banca ${picked.banca}` : ''}</p>
          {picked.preparatory ? <div className="notice" style={{ marginTop: 12 }}>
            <strong>Trilha preparatória, não edital oficial.</strong> As matérias e pesos são uma referência inicial.
            Confira o edital do concurso real quando publicado e ajuste sua trilha.
          </div> : null}
          <h1 style={{ marginTop: 6 }}>{picked.name}</h1>
        </div>
        <div className="panel pad-lg stack-lg">
          <label className="field"><span>Quando é a prova?</span>
            <input className="input" type="date" value={date} onChange={e => setDate(e.target.value)} style={{ maxWidth: 220 }} />
            <small>Se ainda não tem data, deixe em branco. Dá para mudar depois.</small>
          </label>
          <div className="field"><span>Quanto tempo por dia você consegue estudar?</span>
            <div className="seg" role="group" aria-label="Tempo por dia">
              {[30, 60, 90, 120, 180, 240].map(m => <button key={m} type="button" aria-pressed={minutes === m} onClick={() => setMinutes(m)}>{fmtMinutes(m)}</button>)}
            </div>
            <small>O plano do dia cabe nesse tempo.</small>
          </div>
          <div>
            <p className="small" style={{ fontWeight: 650, marginBottom: 8 }}>O que vai cair</p>
            <div className="row wrap" style={{ gap: 6 }}>{picked.subjects.map(s => <span key={s} className="chip">{s}</span>)}</div>
          </div>
          <button className="btn btn-primary btn-lg" onClick={confirm} disabled={busy}>{busy ? 'Montando sua trilha…' : 'Começar a estudar'}</button>
        </div>
      </div>
    )
  }

  return (
    <div className="page narrow">
      <div className="page-head">
        <div>
          <h1>{me.enrollments.length ? 'Trocar de concurso' : 'Para qual concurso você estuda?'}</h1>
          <p>Escolha um concurso já cadastrado ou use um modelo pré-edital. A busca abaixo consulta <strong>somente o catálogo interno</strong>.</p>
        </div>
      </div>
      <div className="row wrap" style={{ marginBottom: 16, gap: 10 }}>
        <a className="btn btn-primary" href="#/descobrir"><Icon name="questoes" /> Buscar publicações na internet</a>
        <a className="btn" href={me.user.is_admin ? "#/admin/edital" : "#/importar-edital"}><Icon name="book"/> Importar edital PDF</a>
        <span className="small muted">Ou escolha uma trilha disponível abaixo.</span>
      </div>
      <input className="input" placeholder="Busque por órgão, cargo ou banca" value={q} onChange={e => setQ(e.target.value)} aria-label="Buscar concurso" style={{ marginBottom: 16 }} />
      {error && <ErrorBox message={error} onRetry={reload} />}
      {loading && !data ? <div className="skeleton" style={{ height: 200 }} /> : (
        <div className="panel">
          {data?.roles.length ? data.roles.map(r => {
            const coverage = r.n_topics ? r.n_lessons / r.n_topics : 0
            const mine = me.enrollments.find(e => e.role_id === r.id)
            return (
              <button key={r.id} className="list-row" onClick={() => { setPicked(r); setDate(r.exam_date || mine?.exam_date || '') }}>
                <span style={{ flex: 1, minWidth: 0 }}>
                  <span className="muted small" style={{ display: 'block' }}>{r.org}{r.banca ? `, ${r.banca}` : ''}{r.year ? ` (${r.year})` : ''}</span>
                  {r.preparatory ? <span className="chip mark">Modelo pré-edital · não é vaga aberta</span> : null}
                  <strong style={{ display: 'block', fontSize: '1.08rem' }}>{r.name}</strong>
                  <span className="tiny muted">{plural(r.subjects.length, 'matéria', 'matérias')}, {plural(r.n_topics, 'tópico', 'tópicos')}, {coverage >= .99 ? 'todas as aulas prontas' : `${pct(coverage)} das aulas prontas`}</span>
                </span>
                {mine && <span className="chip ink">Já inscrito</span>}
                <Icon name="chevron" size={20} />
              </button>
            )
          }) : <Empty title="Nenhum concurso encontrado">{me.user.is_admin ? 'Cadastre um concurso importando o edital.' : 'Peça ao administrador para cadastrar o seu concurso.'}</Empty>}
        </div>
      )}
      <p className="small" style={{ marginTop: 16 }}>
        Não achou? <a href="#/descobrir">Pesquise publicações recentes na internet</a>.
        {me.user.is_admin && <> Também é possível <a href="#/admin/edital">importar o edital</a> para montar um concurso real.</>}
      </p>
    </div>
  )
}

type EdictProposal = {org:string; role:string; banca:string; subjects:{name:string;topics:string[];existing_topics?:number}[];warning?:string}
export function ImportEdict() {
  const [file,setFile] = useState<File|null>(null)
  const [text,setText] = useState('')
  const [hint,setHint] = useState('')
  const [proposal,setProposal] = useState<EdictProposal|null>(null)
  const [source,setSource] = useState('')
  const [busy,setBusy] = useState(false)
  const toast = useToast()
  const requests = useApi<{items:{id:number;org:string;role:string;status:string;role_id:number|null}[]}>('/edital/requests')
  async function preview() {
    setBusy(true)
    try {
      const form = new FormData()
      if (file) form.append('file',file)
      form.append('text',text)
      form.append('role_hint',hint)
      setProposal(await api<EdictProposal>('/edital/preview',{form}))
      if (file) setSource(file.name)
    } catch(e) {toast((e as Error).message,true)} finally {setBusy(false)}
  }
  async function submit() {
    if (!proposal) return
    setBusy(true)
    try {await api('/edital/requests',{body:{proposal,source_note:source}});setProposal(null);setFile(null);setText('');setSource('');toast('Pedido enviado para conferência.');void requests.reload()}
    catch(e){toast((e as Error).message,true)} finally{setBusy(false)}
  }
  return <div className="page narrow stack-lg">
    <header className="page-head"><div><h1>Importar meu edital</h1><p>Extraia os assuntos sem custo e envie a trilha para revisão. Nada é publicado automaticamente.</p></div><a className="btn" href="#/concurso">Voltar</a></header>
    {!proposal ? <section className="panel pad-lg stack">
      <label className="field"><span>PDF do edital (até 8 MB)</span><input className="input" type="file" accept=".pdf" onChange={e=>setFile(e.target.files?.[0]||null)}/></label>
      <label className="field"><span>Ou cole o conteúdo programático</span><textarea className="textarea" value={text} onChange={e=>setText(e.target.value)}/></label>
      <label className="field"><span>Cargo</span><input className="input" value={hint} onChange={e=>setHint(e.target.value)}/></label>
      <button className="btn btn-primary" disabled={busy||(!file&&text.trim().length<60)} onClick={preview}>{busy?'Lendo…':'Analisar edital'}</button>
    </section> : <section className="panel pad-lg stack">
      <h2>Confira a prévia</h2><p className="small muted">{proposal.warning} A geração de conteúdos novos depende de revisão e elaboração; este passo não cria aulas.</p>
      {(['org','role','banca'] as const).map(k=><label key={k} className="field"><span>{k==='org'?'Órgão':k==='role'?'Cargo':'Banca'}</span><input className="input" value={proposal[k]} onChange={e=>setProposal({...proposal,[k]:e.target.value})}/></label>)}
      <label className="field"><span>Referência do edital (link oficial ou nome do arquivo)</span><input className="input" value={source} onChange={e=>setSource(e.target.value)}/></label>
      {proposal.subjects.map((s,i)=><details key={i} className="panel pad disclosure"><summary>{s.name} — {s.topics.length} tópicos; {s.existing_topics||0} possíveis reaproveitamentos</summary><textarea className="textarea" value={s.topics.join('\n')} onChange={e=>setProposal({...proposal,subjects:proposal.subjects.map((x,j)=>j===i?{...x,topics:e.target.value.split('\n')}:x)})}/></details>)}
      <button className="btn btn-primary" disabled={busy||!proposal.org.trim()||!proposal.role.trim()} onClick={submit}>Enviar para revisão</button><button className="btn" onClick={()=>setProposal(null)}>Recomeçar</button>
    </section>}
    <section className="panel pad-lg stack"><h2>Meus pedidos</h2>{requests.data?.items.length?requests.data.items.map(r=><div key={r.id} className="row spread wrap"><span>{r.org} · {r.role}</span><span className="chip">{r.status==='publicado'?'Publicado':r.status==='recusado'?'Recusado':'Em revisão'}</span>{r.status==='publicado'&&<a href="#/concurso">Escolher concurso</a>}</div>):<p className="small muted">Nenhum pedido enviado.</p>}</section>
  </div>
}

// ---------------------------------------------------------------------------
// Hoje
// ---------------------------------------------------------------------------
type Task = { type: string; title: string; detail: string; minutes: number; topic_id?: number; count?: number; accuracy?: number | null }
type Strategy={phase:string;label:string;days_left:number|null;unread:number;missing_lessons:number;reading_minutes:number;reading_capacity_minutes:number|null;daily_reading_minutes:number;reserve_days:number|null;at_risk:boolean;topics_per_day:number|null}
type Plan = { strategy?:Strategy; tasks: Task[]; reviews: { total: number; questions: number; cards: number }; progress: number; counts: Record<string, number>; total_topics: number; streak: number; days_left: number | null; today: { minutes: number; items: number }; minutes_per_day: number; needs_onboarding?: boolean }

const TASK: Record<string, { kind: string; cta: string; href: (t: Task) => string }> = {
  revisao: { kind: 'Revisão', cta: 'Revisar agora', href: () => '/revisao' },
  reforco: { kind: 'Reforço', cta: 'Refazer questões', href: t => `/topico/${t.topic_id}?aba=questoes` },
  aula: { kind: 'Aula', cta: 'Começar a aula', href: t => `/topico/${t.topic_id}` },
  questoes: { kind: 'Questões', cta: 'Resolver questões', href: t => `/topico/${t.topic_id}?aba=questoes` },
  gerar: { kind: 'Aula nova', cta: 'Abrir tópico', href: t => `/topico/${t.topic_id}` },
  simulado: { kind: 'Simulado', cta: 'Escolher simulado', href: () => '/simulados' },
}

export function Today({ me }: { me: Me }) {
  const { data, error, loading, reload } = useApi<Plan>('/today')
  if (loading && !data) return <PageLoading />
  if (error) return <div className="page"><ErrorBox message={error} onRetry={reload} /></div>
  if (!data) return null
  const [next, ...rest] = data.tasks
  const first = me.user.name.split(' ')[0]
  const goal = Math.min(1, data.today.minutes / (data.minutes_per_day || 90))
  return (
    <div className="page today-page">
      <div className="page-head">
        <div>
          <div className="eyebrow">{me.active?.org || "Seu plano de estudos"}</div>
          <h1>Bom estudo, {first}.</h1>
          <p>{data.days_left !== null && data.days_left >= 0 ? `Faltam ${plural(data.days_left, 'dia', 'dias')} para a prova. ` : ''}Sua meta é {fmtMinutes(data.minutes_per_day)} por dia. Restam {fmtMinutes(Math.max(0, data.minutes_per_day - data.today.minutes))} de estudo planejado.</p>
        </div>
      </div>
      <section className="course-quick-links" aria-label="Acesso rápido">{[["/trilha","Minhas matérias","book"],["/questoes","Banco de questões","questoes"],["/simulados","Simulados","timer"],["/revisao","Revisões","revisao"]].map(([url,label,icon])=><a className="panel course-quick-link" key={url} href={"#"+url}><Icon name={icon} size={20}/><strong>{label}</strong><Icon name="chevron" size={16}/></a>)}</section>
      {data.strategy&&<details className="panel pad stack" style={{marginBottom:18}}><summary>Planejamento e estratégia até a prova</summary><div className="stack" style={{marginTop:12}}><div className="row spread wrap"><div><span className="eyebrow">Estratégia até a prova</span><h2>{data.strategy.label}</h2></div><strong>{data.strategy.unread} aulas por concluir</strong></div><div className="row wrap">{[["fundamentos","Fundamentação"],["consolidacao","Consolidação"],["intensificacao","Intensificação"],["reta_final","Reta final"]].map(([id,label])=><span key={id} className={"chip "+(data.strategy!.phase===id?"ink":"")}>{label}</span>)}</div><p className="small muted">Até {fmtMinutes(data.strategy.daily_reading_minutes)} de leitura no plano diário; restante para prática e revisão. {data.strategy.topics_per_day!==null&&data.strategy.reserve_days!==null?`Ritmo estimado: ${data.strategy.topics_per_day.toLocaleString("pt-BR")} aulas/dia, reservando ${data.strategy.reserve_days} dias para revisão intensiva.`:"Defina a data da prova para estimar a cobertura."}</p>{data.strategy.at_risk&&<p className="notice">Com a meta atual, o tempo estimado de leitura das aulas pendentes supera a capacidade planejada. Ajuste o tempo disponível ou priorize os tópicos mais relevantes. Não é garantia de aprovação.</p>}{data.strategy.missing_lessons>0&&<p className="small muted">{data.strategy.missing_lessons} tópicos sem aula publicada — cobertura ainda incompleta.</p>}</div></details>}
      <div className="grid-2">
        <div className="stack-lg">
          {next ? (
            <section className="next-task" aria-label="Próxima tarefa">
              <span className="eyebrow">Próxima atividade</span><div className="task-kind">{TASK[next.type]?.kind} · {fmtMinutes(next.minutes)}</div>
              <h2>{next.title}</h2>
              <p className="muted">{next.detail}{next.type === 'reforco' && next.accuracy != null ? `: você está acertando ${pct(next.accuracy)}` : ''}</p>
              <a className="btn btn-primary btn-lg" style={{ marginTop: 20 }} href={`#${TASK[next.type]?.href(next)}`}>{TASK[next.type]?.cta}</a>
            </section>
          ) : (
            <section className="next-task"><h2>{goal >= 1 ? "Meta de hoje atingida." : "Sem tarefas no plano."}</h2><p className="muted">{goal >= 1 ? "Seu tempo planejado foi cumprido. Se quiser, continue com uma revisão ou pratique um pouco mais." : "Escolha uma matéria ou faça uma atividade extra no seu ritmo."}</p>
              <div className="row wrap" style={{ marginTop: 16 }}><a className="btn btn-primary" href="#/questoes">Resolver questões</a><a className="btn" href="#/simulados">Fazer simulado</a></div></section>
          )}
          {rest.length > 0 && (
            <section>
              <h3 className="section-label">Depois, no seu plano</h3>
              <ul className="task-list panel" style={{ padding: '0 16px' }}>
                {rest.map((t, i) => (
                  <li key={i}>
                    <a className="task-row" href={`#${TASK[t.type]?.href(t)}`}>
                      <span className="bubble">{i + 2}</span>
                      <span style={{ minWidth: 0 }}><span className="task-title" style={{ display: 'block' }}>{t.title}</span><span className="tiny muted">{TASK[t.type]?.kind}, {t.detail}</span></span>
                      <span className="task-min">{fmtMinutes(t.minutes)}</span>
                    </a>
                  </li>
                ))}
              </ul>
            </section>
          )}
        </div>
        <aside className="stack">
          <div className="panel pad stack">
            <div className="row spread"><h3>Hoje</h3><span className="muted small">{fmtMinutes(data.today.minutes)} de {fmtMinutes(data.minutes_per_day)}</span></div>
            <Meter value={goal} tone={goal >= 1 ? 'ok' : undefined} />
            <div className="row spread small">
              <span><strong>{data.streak}</strong> <span className="muted">{data.streak === 1 ? 'dia seguido' : 'dias seguidos'}</span></span>
              <a href="#/revisao"><strong>{data.reviews.total}</strong> para revisar</a>
            </div>
          </div>
          <div className="panel pad stack">
            <div className="row spread"><h3>Seu edital</h3><span className="big-num" style={{ fontSize: '1.5rem' }}>{pct(data.progress)}</span></div>
            <Meter value={data.progress} />
            <div className="legend"><span><i className="sheet-dot" /> {data.counts.novo} a estudar</span><span><i className="sheet-dot estudando" /> {data.counts.estudando} estudando</span><span><i className="sheet-dot dominado" /> {data.counts.dominado} dominados</span>{data.counts.reforco > 0 && <span><i className="sheet-dot reforco" /> {data.counts.reforco} reforço</span>}</div>
            <a className="small" href="#/trilha">Ver matérias e progresso</a>
          </div>
          <details className="panel pad disclosure"><summary>Metas e recompensas</summary><div style={{marginTop:12}}><WalletPanel key={me.user.id}/></div></details>
          {me.active && <div className="panel pad stack"><div className="eyebrow">Objetivo ativo</div><strong>{me.active.role}</strong><span className="small muted">{me.active.org}{me.active.exam_date ? ` · Prova em ${fmtDate(me.active.exam_date)}` : ''}</span><a className="small" href="#/conta">Ajustar objetivo</a></div>}
        </aside>
      </div>
    </div>
  )
}

// ---------------------------------------------------------------------------
// Trilha
// ---------------------------------------------------------------------------
type TrailTopic = { id: number; name: string; status: string; accuracy: number | null; answered: number; has_lesson: number; n_questions: number; read: boolean; attempts?: number; study_days?: number; stable_cards?: number; next_step?: string }
type TrailSubject = { id: number; name: string; weight: number; progress: number; mastered: number; topics: TrailTopic[] }

export function Trail() {
  const { data, error, loading, reload } = useApi<{ subjects: TrailSubject[]; progress: number; counts: Record<string, number> }>('/trail')
  const [selected, setSelected] = useState<number|null>(null)
  const [filter, setFilter] = useState<'todos' | 'pendentes' | 'reforco' | 'lidos'>('todos')
  const [search, setSearch] = useState('')
  const [collapsed,setCollapsed]=useState<Record<string,boolean>>({})
  if (loading && !data) return <PageLoading />
  if (error) return <div className="page"><ErrorBox message={error} onRetry={reload} /></div>
  if (!data) return null
  const normalize=(s:string)=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLocaleLowerCase('pt-BR')
  const keyword=normalize(search.trim())
  const active=data.subjects.find(s=>s.id===selected)
  const visible=active?[active]:data.subjects
  const groups=visible.map(s=>({subject:s,topics:s.topics.filter(t=>
    (filter==='todos'||(filter==='pendentes'&&!t.read)||(filter==='reforco'&&t.status==='reforco')||(filter==='lidos'&&t.read))&&
    (!keyword||normalize(s.name+' '+t.name).includes(keyword)))})).filter(s=>s.topics.length)
  const showLessons=Boolean(active||keyword||filter!=='todos')
  const label=(t:TrailTopic)=>t.status==='dominado'?'Dominado':t.status==='reforco'?'Reforçar':t.read?'Aula estudada':'A estudar'
  return <div className="page course-page">
    <header className="page-head"><div><div className="eyebrow">Meu curso</div><h1>Matérias e aulas</h1><p>Escolha uma matéria e estude no seu ritmo.</p></div><a className="btn" href="#/hoje">Meu plano diário</a></header>
    <section className="course-overview panel pad">
      <div><span className="small muted">Progresso de domínio</span><h2>{pct(data.progress)}</h2><Meter value={data.progress}/></div>
      <div><span className="small muted">Matérias</span><h2>{data.subjects.length}</h2></div>
      <div><span className="small muted">Aulas estudadas</span><h2>{data.subjects.reduce((n,s)=>n+s.topics.filter(t=>t.read).length,0)}/{data.subjects.reduce((n,s)=>n+s.topics.filter(t=>t.has_lesson).length,0)}</h2></div>
      <div><span className="small muted">Questões</span><h2>{data.subjects.reduce((n,s)=>n+s.topics.reduce((a,t)=>a+t.n_questions,0),0).toLocaleString('pt-BR')}</h2></div>
    </section>
    <div className="course-toolbar panel pad stack">
      <label className="field"><span>Buscar matéria, módulo ou aula</span><input className="input" type="search" value={search} onChange={e=>{setSearch(e.target.value);setSelected(null)}} placeholder="Ex.: redes, sub-redes, SQL, LGPD"/></label>
      <div className="row wrap spread"><div className="seg" role="group" aria-label="Filtrar aulas">{([['todos','Todas'],['pendentes','A estudar'],['lidos','Estudadas'],['reforco','Reforço']] as const).map(([v,l])=><button key={v} aria-pressed={filter===v} onClick={()=>setFilter(v)}>{l}</button>)}</div>{active&&<button className="btn btn-sm" onClick={()=>setSelected(null)}>Todas as matérias</button>}</div>
    </div>
    {!showLessons?<section className="course-subject-grid" aria-label="Matérias do curso">
      {data.subjects.map(s=>{const read=s.topics.filter(t=>t.read).length;const lessons=s.topics.filter(t=>t.has_lesson).length;const next=s.topics.find(t=>t.has_lesson&&!t.read);return <article className="panel pad-lg course-subject" key={s.id}>
        <div className="row spread"><span className="hub-icon"><Icon name="book"/></span><span className="tiny muted">{pct(s.progress)} dominado</span></div><h2>{s.name}</h2><p className="small muted">{lessons} aulas · {s.topics.reduce((n,t)=>n+t.n_questions,0)} questões</p><Meter value={lessons?read/lessons:0}/><span className="tiny muted">{read} de {lessons} aulas estudadas</span>
        <button className="btn btn-primary btn-block" onClick={()=>setSelected(s.id)}>Ver módulos e aulas</button>
        {next&&<a className="small" href={'#/topico/'+next.id}>Próxima aula: {next.name.split(' · ').pop()}</a>}
      </article>})}
    </section>:<div className="course-modules stack">
      {groups.map(({subject:s,topics})=>{
        const modules=topics.reduce<Record<string,TrailTopic[]>>((acc,t)=>{const sep=t.name.indexOf(' · ');const module=sep>0?t.name.slice(0,sep):'Fundamentos e aprofundamento';(acc[module]??=[]).push(t);return acc},{})
        return <section className="panel course-subject-detail" key={s.id}><header className="pad-lg"><div className="row spread wrap"><h2>{s.name}</h2><a className="btn btn-sm" href={'#/questoes?materia='+s.id}>Questões da matéria</a></div><p className="small muted">{topics.length} assuntos encontrados</p></header>
          {Object.entries(modules).map(([module,rows])=>{const key=s.id+':'+module;const expanded=!collapsed[key];return <section className="course-module" key={key}><button className="course-module-head" aria-expanded={expanded} onClick={()=>setCollapsed(v=>({...v,[key]:expanded}))}><span><strong>{module}</strong><span className="tiny muted"> · {rows.length} aulas</span></span><Icon name="chevron" size={20}/></button>{expanded&&rows.map(t=><div className="course-lesson-row" key={t.id}><span className={'sheet-dot '+t.status} aria-hidden="true"/><div className="course-lesson-copy"><a href={'#/topico/'+t.id}><strong>{t.name.includes(' · ')?t.name.split(' · ').slice(1).join(' · '):t.name}</strong></a><p className="small muted">{label(t)} · {t.n_questions} questões{t.answered>0?' · '+pct(t.accuracy)+' de acertos':''}</p></div><div className="course-lesson-actions">{t.has_lesson>0&&<a className="btn btn-sm" href={'#/topico/'+t.id}>{t.read?'Rever aula':'Estudar'}</a>}{t.n_questions>0&&<a className="btn btn-sm" href={'#/topico/'+t.id+'?aba=questoes'}>Questões</a>}{!t.has_lesson&&<a className="btn btn-sm" href={'#/topico/'+t.id}>Abrir tópico</a>}</div></div>)}</section>})}
        </section>
      })}
      {!groups.length&&<div className="panel pad-lg muted">Nenhuma aula encontrada. Altere os filtros ou a busca.</div>}
    </div>}
    <section className="panel pad-lg stack"><h2>Ferramentas de aprendizagem</h2><div className="row wrap"><a className="btn" href="#/biblioteca">Biblioteca e favoritos</a><a className="btn" href="#/associacoes">Associações interativas</a><a className="btn" href="#/missao">Missão guiada opcional</a><a className="btn" href="#/mapa">Mapa de conhecimentos</a></div></section>
  </div>
}

export function Loading() { return <div className="page"><Spinner label="Carregando…" /></div> }
