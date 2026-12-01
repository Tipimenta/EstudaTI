import { useCallback, useEffect, useState, type ReactNode } from 'react'
import { api, getToken, go, match, onUnauthorized, onStudyChange, queryParam, setToken, useRoute } from './lib'
import { Icon, PageLoading, ToastProvider } from './components/ui'
import { AuthPage, ChooseExam, Today, Trail } from './pages/Start'
import { QuestionsPage, ReviewPage, FlashcardLibrary, TopicPage } from './pages/Study'
import { Account, DiscursivaPage, Discursivas, ExamRun, Simulados, StatsPage } from './pages/Exams'
import { AdminEdital, AdminHome, AdminProva, AdminQuestions, AdminRole, AdminTopic } from './pages/Admin'
import { ContentQualityPage } from './pages/Quality'
import { DiscoveryPage } from './pages/Discovery'
import { BiriguiAccessPage } from './pages/Birigui'
import { AssociacoesPage } from './pages/Associacoes'
import { ProvasAccessPage, ProvaAccessRun } from './pages/ProvasAccess'

export type Enrollment = { id: number; role_id: number; exam_date: string | null; minutes_per_day: number; active: number; role: string; question_style: string; org: string; exam: string; banca: string }
export type Me = { user: { id: number; name: string; email: string; is_admin: boolean }; enrollments: Enrollment[]; active: Enrollment | null; ai: { enabled: boolean } }

const NAV: [string, string, string][] = [
  ['/hoje', 'Início', 'home'],
  ['/estudar', 'Estudar', 'book'],
  ['/praticar', 'Praticar', 'questoes'],
  ['/revisao', 'Revisar', 'revisao'],
  ['/desempenho', 'Evolução', 'desempenho'],
]

const GROUPS: Record<string, string[]> = {
  '/hoje': ['/', '/hoje'],
  '/estudar': ['/estudar', '/trilha', '/topico/', '/associacoes'],
  '/praticar': ['/praticar', '/questoes', '/simulados', '/simulado/', '/provas-access', '/prova-access/', '/discursivas', '/discursiva/'],
  '/revisao': ['/revisao', '/flashcards'],
  '/desempenho': ['/desempenho'],
}
const navActive = (href: string, path: string) => (GROUPS[href] || []).some(p => p.endsWith('/') && p !== '/' ? path.startsWith(p) : path.split('?')[0] === p)

function Hub({ study, me }: { study: boolean; me: Me }) {
  const items = study ? [
    ['/trilha', 'Aulas por matéria', 'Siga a trilha do seu edital, no seu ritmo.', 'book'],
    ['/associacoes', 'Aprender por associação', 'Conecte conceitos em atividades interativas.', 'trilha'],
  ] : [
    ['/questoes', 'Resolver questões', 'Treine por assunto, prioridade ou erros.', 'questoes'],
    ['/provas-access', 'Provas anteriores ACCESS', 'Cadernos reais, cartão-resposta e 165 comentários.', 'simulados'],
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

  const needsExam = !me.active && !path.startsWith('/admin') && path !== '/conta' && path !== '/descobrir' && path !== '/birigui'
  let page: ReactNode
  let m: Record<string, string> | null
  if (needsExam || path === '/concurso') page = <ChooseExam me={me} onDone={loadMe} />
  else if (path === '/descobrir') page = <DiscoveryPage me={me} />
  else if (path === '/birigui') page = <BiriguiAccessPage isAdmin={me.user.is_admin} />
  else if (path === '/estudar' || path === '/praticar') page = <Hub study={path === '/estudar'} me={me} />
  else if (path.split('?')[0] === '/associacoes') page = <AssociacoesPage key={path} />
  else if (path === '/provas-access') page = <ProvasAccessPage />
  else if ((m = match('/prova-access/:id', path))) page = <ProvaAccessRun key={m.id} id={Number(m.id)} />
  else if (path === '/' || path === '/hoje') page = <Today me={me} />
  else if (path === '/trilha') page = <Trail />
  else if ((m = match('/topico/:id', path))) page = <TopicPage key={`${me.user.id}:${m.id}`} id={Number(m.id)} userId={me.user.id} />
  else if (path.startsWith('/questoes')) page = <QuestionsPage aiEnabled={me.ai.enabled} />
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
          <a className="nav-link" href="#/birigui" aria-current={path === '/birigui' ? 'page' : undefined}><Icon name="flag" />Projeto Birigui</a>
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
              <a className="top-action" href="#/birigui" aria-label="Projeto Birigui"><Icon name="flag" size={20} /></a>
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
