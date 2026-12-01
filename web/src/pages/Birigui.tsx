import { useState } from 'react'
import { api, go, useApi } from '../lib'
import { ErrorBox, PageLoading, useToast } from '../components/ui'

type Group = {
  name: string; questions_target: number; topics: number
  lessons: number; questions: number; flashcards: number; completed: number
}
type Syllabus = { name: string; items: { code: string; title: string }[] }
type AuditTopic = { id: number; name: string; subject: string }
type AuditItem = { code: string; title: string; status: string; urgency: string; lessons: number; questions: number; cards: number; explained: number; examples: AuditTopic[] }
type AuditSection = { name: string; missing: number; weak: number; items: AuditItem[] }
type Audit = { sections: AuditSection[]; total: number; without_material: number; needs_questions: number; notice: string }
type Overview = {
  exam: string; banca: string; edital: string; edital_url: string
  publications_url: string; exam_date: string; time: string
  days_left: number; role_id: number | null; active: boolean
  valid_blueprint: boolean
  format: { total: number; alternatives: number; duration_minutes: number; approval_minimum: number; min_each_group: number }
  groups: Group[]; syllabus: Syllabus[]; audit: Audit | null
  recommendation: string; caveat: string
}

export function BiriguiAccessPage({ isAdmin = false }: { isAdmin?: boolean }) {
  const { data, error, loading, reload } = useApi<Overview>('/birigui/overview')
  const [busy, setBusy] = useState(false)
  const toast = useToast()

  async function startOfficialExam() {
    if (!data?.active) {
      toast('Selecione primeiro o cargo de Analista de TI de Birigui.', true)
      go('/concurso')
      return
    }
    setBusy(true)
    try {
      const result = await api<{ id: number }>('/simulados/start', {
        body: { official_format: true },
      })
      go('/simulado/' + result.id)
    } catch (e) {
      toast((e as Error).message, true)
    } finally {
      setBusy(false)
    }
  }

  if (loading && !data) return <div className="page"><PageLoading /></div>
  if (error || !data) return <div className="page">
    <ErrorBox message={error || 'Não foi possível consultar o edital.'} onRetry={reload} />
  </div>
  const completeLessons = data.groups.reduce((s, g) => s + g.completed, 0)
  const totalLessons = data.groups.reduce((s, g) => s + g.lessons, 0)

  return (
    <div className="page stack-lg">
      <div className="page-head">
        <div>
          <div className="small muted">Concurso prioritário · Instituto ACCESS</div>
          <h1>Projeto Birigui — 1º lugar</h1>
          <p>Analista de Tecnologia da Informação · Edital nº 220/2026, retificações I e II.</p>
          <p className="small muted">Prova prevista em {new Date(data.exam_date + 'T12:00:00').toLocaleDateString('pt-BR')}
            {' · '}{data.time}{' · '}{data.days_left} dias restantes
          </p>
        </div>
        <div className="row wrap" style={{ gap: 8 }}>
          <a className="btn" href={data.edital_url} target="_blank" rel="noopener noreferrer">
            Abrir edital consolidado ↗
          </a>
          <a className="btn" href={data.publications_url} target="_blank" rel="noopener noreferrer">
            Retificações oficiais ↗
          </a>
        </div>
      </div>

      <div className="panel pad-lg stack">
        <div className="row spread wrap" style={{ gap: 12 }}>
          <div>
            <h2>Simulado no formato exato do edital</h2>
            <p className="small muted">10 Português + 10 Raciocínio e Matemática + 10 Gerais + 10 TI
              {' · '}4 alternativas por questão · 240 minutos</p>
          </div>
          <button className="btn btn-primary" disabled={busy || !data.valid_blueprint} onClick={startOfficialExam}>
            {busy ? 'Preparando…' : 'Iniciar simulado ACCESS — 40 questões'}
          </button>
        </div>
        {!data.active && <div className="notice">
          Sua matrícula ativa ainda não é a trilha Birigui/Analista de TI.
          <a href="#/concurso"> Escolher esse cargo</a> para registrar progresso e realizar o simulado.
        </div>}
        <p className="small muted">O simulado usa questões autorais com quatro alternativas.
          Não são questões oficiais da ACCESS. A seleção interna de áreas de TI é didática;
          o edital fixa somente 10 questões de Conhecimentos Específicos no conjunto.</p>
      </div>

      <div className="panel pad-lg stack">
        <h2>Acompanhar preparação por bloco da prova</h2>
        <p className="small muted">Metas de estudo: concluir as aulas úteis, fazer questões,
          revisar erros e atingir consistência acima de 90% em simulados distintos.
          A quantidade de tópicos não equivale, por si, a domínio.</p>
        <div className="grid-2" style={{ gap: 12 }}>
          {data.groups.map(g => <div className="panel pad" key={g.name}>
            <h3>{g.name}</h3>
            <div className="small muted" style={{ marginTop: 7 }}>10 questões na prova</div>
            <p style={{ marginTop: 8 }}><strong>{g.completed}/{g.lessons}</strong> aulas concluídas</p>
            <div className="small muted">{g.topics} tópicos · {g.questions} questões de treino
              {' · '}{g.flashcards} flashcards</div>
            <div style={{ marginTop: 10 }}>
              <div style={{ background: 'var(--line, #e5e7eb)', height: 8, borderRadius: 10, overflow: 'hidden' }}>
                <div style={{ height: '100%', width: (g.lessons ? 100 * g.completed / g.lessons : 0) + '%',
                  background: 'var(--accent, #dc731b)' }} />
              </div>
            </div>
          </div>)}
        </div>
        <p className="small muted">{completeLessons} de {totalLessons} aulas concluídas nos blocos da prova.
          Isso é progresso de leitura, não percentual de cobertura do edital ou chance de aprovação.</p>
        <div className="row wrap" style={{ gap: 10 }}>
          <a className="btn btn-primary" href="#/trilha">Continuar aulas</a>
          <a className="btn" href="#/questoes">Treinar questões</a>
          <a className="btn" href="#/associacoes">Aprender por associação</a>
          <a className="btn" href="#/revisao">Revisar flashcards</a>
          <a className="btn" href="#/desempenho">Analisar erros</a>
        </div>
      </div>

      <div className="panel pad-lg stack">
        <h2>Aprender por Associação — sem ficar só lendo</h2>
        <p>Relacione conceitos e definições, organize processos, resolva situações reais
          e complete analogias. São 24 atividades que cobrem os quatro blocos da prova
          com explicação de cada resposta e acompanhamento das tentativas.</p>
        <div className="row wrap">
          <a className="btn btn-primary" href="#/associacoes">Começar treino por associação</a>
          <span className="small muted">Aprendizado ativo para fixar ideias e aplicar regras.</span>
        </div>
      </div>

      <div className="panel pad-lg stack">
        <h2>Checklist fiel ao Anexo II</h2>
        <p className="small muted">
          Os itens abaixo transcrevem em forma resumida a estrutura dos temas oficiais.
          Use-os para não deixar assuntos de fora. Sua existência aqui não comprova que
          todos já possuem material suficiente ou foram dominados.
        </p>
        {data.syllabus.map(section => <details key={section.name} className="panel pad">
          <summary style={{ cursor: 'pointer', fontWeight: 700 }}>{section.name}
            {' · '}{section.items.length} grupos do edital</summary>
          <div className="stack" style={{ marginTop: 12 }}>
            {section.items.map(item => <div key={item.code} className="small">
              <strong>{item.code}</strong> — {item.title}
            </div>)}
          </div>
        </details>)}
      </div>


      {data.audit && <div className="panel pad-lg stack">
        <h2>Auditoria por subitem do edital</h2>
        <p className="small muted">{data.audit.notice}</p>
        <div className="row wrap" style={{ gap: 14 }}>
          <strong>{data.audit.total} subitens examinados</strong>
          <span className="chip mark">{data.audit.without_material} sem aula localizada por título</span>
          <span className="chip">{data.audit.needs_questions} para reforçar exercícios</span>
        </div>
        {data.audit.sections.map(section => (
          <details key={section.name} className="panel pad" open={section.missing > 0}>
            <summary style={{ cursor: 'pointer', fontWeight: 700 }}>
              {section.name} · {section.missing} sem material indicado · {section.weak} com pouca prática
            </summary>
            <div className="stack" style={{ marginTop: 12, gap: 12 }}>
              {section.items.map(item => (
                <div className="stack" key={item.code} style={{ borderBottom: '1px solid var(--line, #ddd)', paddingBottom: 10, gap: 6 }}>
                  <div className="row wrap" style={{ gap: 8 }}>
                    <strong>{item.code}</strong>
                    <span className="small" style={{ flex: 1 }}>{item.title}</span>
                    <span className={`chip ${item.urgency === 'alta' ? 'mark' : ''}`}>{item.status}</span>
                  </div>
                  <div className="tiny muted">
                    {item.lessons} aulas correspondentes por título · {item.questions} questões ·
                    {' '}{item.cards} flashcards · {item.explained} questões com justificativas registradas
                  </div>
                  {item.examples.length > 0 && (
                    <div className="row wrap" style={{ gap: 8 }}>
                      {item.examples.map(t => (
                        <a key={t.id} className="small" href={`#/topico/${t.id}`}>
                          Estudar: {t.name}
                        </a>
                      ))}
                    </div>
                  )}
                </div>
              ))}
            </div>
          </details>
        ))}
      </div>}

      <div className="panel pad-lg stack">
        <h2>Treine com provas anteriores do Instituto ACCESS</h2>
        <p className="small muted">
          Estes documentos são provas reais de outros concursos da mesma banca,
          disponíveis no portal da organizadora. Use-os para conhecer textos longos,
          alternativas próximas, assertivas e complexidade das questões. Eles não substituem
          o edital de Birigui e podem ter distribuição e número de alternativas diferentes.
          As questões do simulador do Estuda continuam identificadas como autorais.
        </p>
        <div className="stack" style={{ gap: 10 }}>
          <a href="https://anexos-r2.selecao.net.br/uploads/422/concursos/160/anexos/50a54923-7b1c-4b79-8fae-bdf3fb6c5a47.pdf"
            target="_blank" rel="noopener noreferrer">
            Prova ACCESS — Analista de Tecnologia da Informação (2026) ↗
          </a>
          <a href="https://anexos.cdn.selecao.net.br/uploads/422/concursos/141/anexos/cc7286ed-68d9-4a3d-969c-1c572f39fbdf.pdf"
            target="_blank" rel="noopener noreferrer">
            Prova ACCESS — Analista em Tecnologia da Informação (2025) ↗
          </a>
        </div>
        <p className="tiny muted">
          Consulte os respectivos gabaritos e retificações nas páginas oficiais dos
          concursos de origem antes de corrigir essas provas.
        </p>
        {isAdmin && <div className="row wrap">
          <a className="btn btn-primary" href="#/admin/prova">Transformar caderno + gabarito em simulado clicável</a>
          <span className="small muted">O importador aceita links HTTPS públicos ou arquivos enviados;
            você revisa alternativas e gabarito antes de publicar.</span>
        </div>}
      </div>

      <div className="panel pad-lg stack">
        <h2>Estratégia até fevereiro</h2>
        <p>Minha recomendação de meta é <strong>36 ou mais acertos em 40</strong>,
          não apenas os 20 necessários para atingir a nota mínima. Nenhum resultado de treino
          garante colocação, que depende do desempenho dos demais candidatos.</p>
        <p className="small">Estude todos os quatro blocos toda semana; faça um diagnóstico inicial,
          revise os erros no dia seguinte e realize simulados completos regularmente.
          Na reta final, priorize os temas em que sua taxa de erro permanece mais alta.</p>
        <p className="small muted">{data.caveat}</p>
      </div>
    </div>
  )
}
