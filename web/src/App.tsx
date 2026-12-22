import { useCallback, useEffect, useState, type ReactNode } from 'react'
import { api, getToken, go, match, onUnauthorized, onStudyChange, queryParam, setToken, useRoute } from './lib'
import { Icon, PageLoading, ToastProvider } from './components/ui'
import { AuthPage, ChooseExam, ImportEdict, Today, Trail } from './pages/Start'
import { QuestionsPage, ReviewPage, FlashcardLibrary, TopicPage } from './pages/Study'
import { Account, DiscursivaPage, Discursivas, ExamRun, Simulados, StatsPage } from './pages/Exams'
import { AdminEdital, AdminHome, AdminProva, AdminQuestions, AdminRole, AdminTopic } from './pages/Admin'
import { ContentQualityPage } from './pages/Quality'
import { DiscoveryPage } from './pages/Discovery'
import { BiriguiAccessPage } from './pages/Birigui'
import { AssociacoesPage } from './pages/Associacoes'
import { ProvasAccessPage, ProvaAccessRun, AccessPracticePage } from './pages/ProvasAccess'
import { MissionPage, DiagnosticPage, LibraryPage, MapPage } from './pages/Learning'

export type Enrollment = { id: number; role_id: number; exam_date: string | null; minutes_per_day: number; active: number; role: string; question_style: string; org: string; exam: string; banca: string }
export type Me = { user: { id: number; name: string; email: string; is_admin: boolean }; enrollments: Enrollment[]; active: Enrollment | null; ai: { enabled: boolean } }

const NAV: [string, string, string][] = [
  ['/hoje', 'Início', 'home'],
  ['/trilha', 'Matérias', 'book'],
  ['/questoes', 'Questões', 'questoes'],
  ['/revisao', 'Revisar', 'revisao'],
  ['/desempenho', 'Evolução', 'desempenho'],
]

const GROUPS: Record<string, string[]> = {
  '/hoje': ['/', '/hoje', '/pmsp'],
  '/trilha': ['/estudar', '/trilha', '/topico/', '/associacoes', '/missao', '/biblioteca', '/mapa'],
  '/questoes': ['/praticar', '/diagnostico', '/questoes', '/questoes-access', '/simulados', '/simulado/', '/provas-access', '/prova-access/', '/discursivas', '/discursiva/'],
  '/revisao': ['/revisao', '/flashcards'],
  '/desempenho': ['/desempenho'],
}
const navActive = (href: string, path: string) => (GROUPS[href] || []).some(p => p.endsWith('/') && p !== '/' ? path.startsWith(p) : path.split('?')[0] === p)

function Hub({ study, me }: { study: boolean; me: Me }) {
  const items = study ? [
    ['/missao', 'Missão de estudo', 'Entender, explicar, memorizar e aplicar.', 'trilha'],
    ['/biblioteca', 'Biblioteca pessoal', 'Busque dentro das aulas e acesse favoritos.', 'book'],
    ['/trilha', 'Aulas por matéria', 'Siga a trilha do seu edital, no seu ritmo.', 'book'],
    ['/associacoes', 'Aprender por associação', 'Conecte conceitos em atividades interativas.', 'trilha'],
  ] : [
    ['/diagnostico', 'Diagnóstico por matéria', 'Descubra seu nível com uma amostra de questões.', 'questoes'],
    ['/questoes', 'Resolver questões', 'Treine por assunto, prioridade ou erros.', 'questoes'],
    ...((me.active?.banca.toLowerCase().includes('access') || me.active?.org.toLowerCase().includes('petrobras')) ? [['/provas-access', 'Provas anteriores oficiais', 'Cadernos reais, prática avulsa, cartão-resposta e comentários.', 'simulados']] : []),
    ['/simulados', 'Simulados', 'Treine com tempo e acompanhe a pontuação.', 'timer'],
    ['/discursivas', 'Discursivas', 'Pratique respostas escritas e receba avaliação.', 'discursivas'],
  ]
  return <div className="page narrow hub-page">
    <header className="page-head"><div><div className="eyebrow">{study ? 'Seu conhecimento' : 'Seu treinamento'}</div><h1>{study ? 'Estudar' : 'Praticar'}</h1><p>{study ? 'Escolha como quer aprender hoje.' : 'Coloque o que aprendeu em prática.'}</p></div></header>
    <section className="hub-list panel" aria-label={study ? 'Métodos de estudo' : 'Tipos de prática'}>
      {items.map(([href, title, detail, icon]) => <a className="hub-row" href={`#${href}`} key={href}><span className="hub-icon"><Icon name={icon} size={23} /></span><span className="hub-copy"><strong>{title}</strong><span>{detail}</span></span><Icon name="chevron" size={18} /></a>)}
    </section>
    {study && me.active?.org.toLowerCase().includes('birigui') && <a href="#/birigui" className="goal-link panel"><span><strong>Preparação para Birigui</strong><span className="muted small">Edital, estratégia e cobertura dos conteúdos.</span></span><Icon name="chevron" size={18} /></a>}
  </div>
}

function PmspGoal() {
  const blocks = [['Português',20],['Matemática',15],['Conhecimentos gerais',15],['Informática básica',5],['Administração pública',5]] as const
  return <div className="page narrow stack-lg">
    <header className="page-head"><div><div className="eyebrow">Edital DP-4/321/26 · VUNESP</div><h1>Projeto PM-SP</h1><p>Aluno-Soldado · prova prevista em 28/02/2027.</p></div></header>
    <section className="panel pad-lg stack"><h2>Como é a prova</h2><p>60 questões objetivas e redação de até 30 linhas; duração conjunta de 5 horas. Mínimos: 30/60 na objetiva e 20/40 na redação.</p>{blocks.map(([label,n])=><div key={label} className="row spread"><span>{label}</span><strong>{n}</strong></div>)}<a className="btn btn-primary" href="#/simulados">Fazer simulado de treino</a><a className="btn" href="#/discursivas">Treinar redação</a></section>
    <section className="panel pad-lg stack"><h2>Seu plano de preparação</h2><p>Trilha inicial de fundamentos, aulas compartilhadas e questões autorais. Atualidades factuais, aprofundamento de legislação e provas anteriores ainda precisam de ampliação.</p><a className="btn" href="#/trilha">Ver matérias</a></section>
    <details className="panel pad-lg disclosure"><summary>Demais etapas</summary><p>Exames de aptidão física, saúde e psicológicos, avaliação de conduta social, reputação e idoneidade, e análise de documentos. Consulte o edital e as convocações oficiais antes de cada fase.</p><a href="https://www.vunesp.com.br/">Consultar VUNESP</a></details>
  </div>
}

export default function App() {
  return <ToastProvider><Root /></ToastProvider>
}

function Root() {
  const path = useRoute()
  const [me, setMe] = useState<Me | null>(null)
  const [config, setConfig] = useState<{ has_users: boolean; signup: boolean } | null>(null)
  const [booting, setBooting] = useState(true)
  const [reviews, setReviews] = useState(0)

  const loadMe = useCallback(async () => {
    if (!getToken()) { setMe(null); setBooting(false); return }
    try { setMe(await api<Me>('/me')) } catch { setMe(null) } finally { setBooting(false) }
  }, [])
  useEffect(() => {
    api('/config').then(setConfig).catch(() => setConfig({ has_users: true, signup: true }))
    loadMe()
    return onUnauthorized(() => { setToken(''); setMe(null) })
  }, [loadMe])
  useEffect(() => {
    if (!me?.active) { setReviews(0); return }
    let disposed = false
    let timer: ReturnType<typeof setTimeout> | undefined
    let revision = 0
    const refresh = () => {
      const current = ++revision
      api<{total: number}>('/review/count').then(d => { if (!disposed && current === revision) setReviews(d.total || 0) }).catch(() => {})
    }
    const changed = () => { revision++; clearTimeout(timer); timer = setTimeout(refresh, 350) }
    refresh()
    const off = onStudyChange(changed)
    const visible = () => { if (document.visibilityState === 'visible') refresh() }
    document.addEventListener('visibilitychange', visible)
    return () => { disposed = true; clearTimeout(timer); off(); document.removeEventListener('visibilitychange', visible) }
  }, [me?.user.id, me?.active?.id])

  if (booting) return <div className="main"><PageLoading /></div>
  if (!me) return <AuthPage config={config} onLogin={() => { setBooting(true); loadMe().then(() => go('/hoje')) }} />

  const birigui = !!me.active?.org.toLowerCase().includes('birigui')
  const pmsp = me.active?.role === 'Aluno-Soldado PM' && !!me.active?.org.includes('Polícia Militar')
  const needsExam = !me.active && !path.startsWith('/admin') && path !== '/conta' && path !== '/descobrir' && path !== '/birigui' && path !== '/importar-edital'
  let page: ReactNode
  let m: Record<string, string> | null
  if (needsExam || path === '/concurso') page = <ChooseExam me={me} onDone={loadMe} />
  else if (path === '/descobrir') page = <DiscoveryPage me={me} />
  else if (path === '/importar-edital') page = <ImportEdict />
  else if (path === '/birigui' && birigui) page = <BiriguiAccessPage isAdmin={me.user.is_admin} />
  else if (path === '/pmsp' && pmsp) page = <PmspGoal />
  else if (path === '/estudar' || path === '/praticar') page = <Hub study={path === '/estudar'} me={me} />
  else if (path.split('?')[0] === '/associacoes') page = <AssociacoesPage key={path} />
  else if (path === '/questoes-access') page = <AccessPracticePage />
  else if (path === '/provas-access') page = <ProvasAccessPage />
  else if ((m = match('/prova-access/:id', path))) page = <ProvaAccessRun key={m.id} id={Number(m.id)} />
  else if (path === '/' || path === '/hoje') page = <Today me={me} />
  else if (path.split('?')[0] === '/missao') page = <MissionPage key={path} />
  else if (path === '/diagnostico') page = <DiagnosticPage />
  else if (path === '/biblioteca') page = <LibraryPage />
  else if (path.split('?')[0] === '/mapa') page = <MapPage key={path} />
  else if (path === '/trilha') page = <Trail />
  else if ((m = match('/topico/:id', path))) page = <TopicPage key={`${me.user.id}:${m.id}`} id={Number(m.id)} userId={me.user.id} />
  else if (path.startsWith('/questoes')) page = <QuestionsPage key={path} aiEnabled={me.ai.enabled} />
  else if (path === '/revisao') page = <ReviewPage aiEnabled={me.ai.enabled} />
  else if (path === '/flashcards') page = <FlashcardLibrary />
  else if (path === '/simulados') page = <Simulados me={me} />
  else if ((m = match('/simulado/:id', path))) page = <ExamRun key={m.id} id={Number(m.id)} />
  else if (path === '/desempenho') page = <StatsPage />
  else if (path === '/discursivas') page = <Discursivas />
  else if ((m = match('/discursiva/:id', path))) page = <DiscursivaPage key={m.id} id={Number(m.id)} />
  else if (path === '/conta') page = <Account me={me} onChange={loadMe} />
  else if (me.user.is_admin && path === '/admin') page = <AdminHome />
  else if (me.user.is_admin && path === '/admin/qualidade') page = <ContentQualityPage />
  else if (me.user.is_admin && path.split('?')[0] === '/admin/edital') page = <AdminEdital />
  else if (me.user.is_admin && path.split('?')[0] === '/admin/prova') page = <AdminProva />
  else if (me.user.is_admin && path.startsWith('/admin/questoes')) page = <AdminQuestions key={path} prova={queryParam('prova')} />
  else if (me.user.is_admin && (m = match('/admin/cargo/:id', path))) page = <AdminRole key={m.id} id={Number(m.id)} />
  else if (me.user.is_admin && (m = match('/admin/topico/:id', path))) page = <AdminTopic key={m.id} id={Number(m.id)} />
  else page = <div className="page"><h1>Página não encontrada</h1><p style={{ marginTop: 12 }}><a href="#/hoje">Voltar para Hoje</a></p></div>

  const focus = path.startsWith('/simulado/') || path.startsWith('/prova-access/')
  const current = (href: string) => navActive(href, path) ? 'page' : undefined
  return (
    <div className={focus ? "shell focus-shell" : "shell"}>
      {!focus && (
        <nav className="rail" aria-label="Principal">
          <a className="brand" href="#/hoje"><span className="brand-mark" />Estuda</a>
          <div className="nav-heading">Estudos</div>
          {NAV.map(([h, l, i]) => <a key={h} className="nav-link" href={`#${h}`} aria-current={current(h)}><Icon name={i} />{l}{h === '/revisao' && reviews > 0 && <span className="count">{reviews}</span>}</a>)}
          <div className="rail-sep" />
          <div className="nav-heading">Seu objetivo</div>
          <a className="nav-link" href={birigui ? "#/birigui" : pmsp ? "#/pmsp" : "#/concurso"}><Icon name="flag" />{birigui ? "Projeto Birigui" : pmsp ? "Projeto PM-SP" : "Meu concurso"}</a>
          <a className="nav-link" href="#/descobrir" aria-current={path === '/descobrir' ? 'page' : undefined}><Icon name="search" />Buscar concursos</a>
          {me.user.is_admin && <><div className="rail-sep" /><div className="nav-heading">Gestão</div><a className="nav-link" href="#/admin" aria-current={path.startsWith('/admin') ? 'page' : undefined}><Icon name="admin" />Administração</a></>}
          <div className="rail-foot">
            <a href="#/conta" className="nav-link account-link"><Icon name="user" /><span><strong>Minha conta</strong><small>{me.active?.org || 'Configurações'}</small></span></a>
          </div>
        </nav>
      )}
      <main className="main" id="conteudo">
        {!focus && (
          <div className="mobile-top">
            <a className="brand" href="#/hoje" style={{ padding: 0 }}><span className="brand-mark" />Estuda</a>
            <div className="mobile-actions">
              <a className="top-action" href={birigui ? "#/birigui" : pmsp ? "#/pmsp" : "#/concurso"} aria-label="Meu concurso"><Icon name="flag" size={20} /></a>
              <a className="top-action" href="#/descobrir" aria-label="Buscar concursos"><Icon name="search" size={20} /></a>
              {me.user.is_admin && <a className="top-action" href="#/admin" aria-label="Administração"><Icon name="admin" size={20} /></a>}
              <a className="top-action profile-action" href="#/conta" aria-label="Minha conta"><Icon name="user" size={20} /></a>
            </div>
          </div>
        )}
        {page}
      </main>
      {!focus && (
        <nav className="tabbar" aria-label="Principal">
          {NAV.map(([h, l, i]) => <a key={h} href={`#${h}`} aria-current={current(h)}><span className="tab-icon"><Icon name={i} />{h === '/revisao' && reviews > 0 && <span className="tab-count">{reviews > 99 ? '99+' : reviews}</span>}</span><span>{l}</span></a>)}
        </nav>
      )}
    </div>
  )
}
