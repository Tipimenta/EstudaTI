import { useState } from 'react'
import { api, go, useApi } from '../lib'
import { ErrorBox, PageLoading, useToast } from '../components/ui'

type Group = {
  name: string; questions_target: number; topics: number
  lessons: number; questions: number; flashcards: number; completed: number
}
type Syllabus = { name: string; items: { code: string; title: string }[] }
type AuditTopic = { id: number; name: string; subject: string }
type AuditItem = { code: string; title: string; status: string; urgency: string; lessons: number; questions: number; cards: number; explained: number; examples: AuditTopic[]; facets?: {name:string;lessons:number;questions:number;examples:AuditTopic[]}[] }
type AuditSection = { name: string; missing: number; weak: number; items: AuditItem[] }
type InventoryTopic={id:number;name:string;subject:string;questions:number;reasoned:number;invalid_questions?:number;has_lesson:boolean;guided?:boolean;review:{date:string;source:string;kind:string}|null}
type Audit = { readiness?:{structurally_ready:boolean;checks:Record<string,boolean>;blocking:string[];topics_under_5:number;topics_under_15:number;lessons_without_source_review:number;future_question_target:number;notice:string};valid_questions?:number;fully_reasoned_questions?:number;invalid_questions?:number;incomplete_rationales?:number;facets_total?:number;facets_without_lesson?:number;guided_lessons?:number;adapted_lessons?:number;source_checked_lessons?:number;published_lessons?:number;inventory?:InventoryTopic[];under_15?:number;sections: AuditSection[]; total: number; without_material: number; needs_questions: number; notice: string }
type Overview = {
  exam: string; banca: string; edital: string; edital_url: string
  publications_url: string; exam_date: string; time: string
  days_left: number; role_id: number | null; active: boolean
  valid_blueprint: boolean
  format: { total: number; alternatives: number; duration_minutes: number; approval_minimum: number; min_each_group: number }
  groups: Group[]; syllabus: Syllabus[]; audit: Audit | null
  recommendation: string; caveat: string
}

const ACCESS_PRIOR = [
  {
    title: 'UNIPAMPA · Analista de TI · 2026 · Tipo 1 (branco)',
    note: '50 questões, quatro alternativas; ótima referência de formato. Confira no gabarito o bloco PROVA 1 do cargo e localidade correspondente.',
    year: 2026, duration: 240,
    exam: 'https://anexos-r2.selecao.net.br/uploads/422/concursos/160/anexos/3f97532c-1aeb-4dc7-8d0d-b42291f57128.pdf',
    key: 'https://anexos-r2.selecao.net.br/uploads/422/concursos/160/anexos/96551876-0483-4c98-b9e7-9475572c8cfc.pdf',
    official: 'https://access.selecao.net.br/informacoes/160/',
  },
  {
    title: 'UFAC · Analista em TI · 2025 · Tipo 4 (azul)',
    note: 'Caderno de 2025. O gabarito de 30/09 recebeu reexame em 09/10: a questão 37 do TIPO 4 foi anulada. Confira manualmente antes de publicar.',
    year: 2025, duration: 240,
    exam: 'https://anexos.cdn.selecao.net.br/uploads/422/concursos/141/anexos/cc7286ed-68d9-4a3d-969c-1c572f39fbdf.pdf',
    key: 'https://anexos.cdn.selecao.net.br/uploads/422/concursos/141/anexos/2ab6d768-d948-4530-9a37-c1bd77e889db.pdf',
    correction: 'https://anexos.cdn.selecao.net.br/uploads/422/concursos/141/anexos/c41844ee-48c2-4bf6-b801-5a292d532f2f.pdf',
    official: 'https://access.selecao.net.br/informacoes/141/',
  },
  {
    title: 'UFJ · Analista de TI — Sistemas · 2023',
    note: '55 questões, cinco alternativas. O gabarito retificado contém diversos cargos; selecione somente Analista de TI — Sistemas.',
    year: 2023, duration: 240,
    exam: 'https://anexos.cdn.selecao.net.br/uploads/422/concursos/93/anexos/lQq0IJVCswcb5eIyVJ8pKeWwYeVQR68YAbBDy0Qp.pdf',
    key: 'https://anexos.cdn.selecao.net.br/uploads/422/concursos/93/anexos/PkT4gK18RgCP4HhpaQ1anX4DvgveIR1w9XMiISks.pdf',
    official: 'https://access.selecao.net.br/informacoes/93/',
  },
]

export function BiriguiAccessPage({ isAdmin = false }: { isAdmin?: boolean }) {
  const { data, error, loading, reload } = useApi<Overview>('/birigui/overview')
  const [busy, setBusy] = useState(false)
  const [inventorySubject,setInventorySubject]=useState("")
  const [inventoryMode,setInventoryMode]=useState("weak")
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
  const totalQuestions = data.groups.reduce((s, g) => s + g.questions, 0)
  const inventory = data.audit?.inventory || []
  const editorialGap = inventory.reduce((s,t)=>s+Math.max(0,15-t.questions),0)
  const rankedGaps = inventory.filter(t=>t.questions<15).sort((a,b)=>a.questions-b.questions||a.name.localeCompare(b.name)).slice(0,5)

  return (
    <div className="page stack-lg birigui-page">
      <div className="page-head">
        <div>
          <div className="small muted">Concurso prioritário · Instituto ACCESS</div>
          <h1>Projeto Birigui</h1>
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
          Não são questões oficiais da ACCESS. O sorteio privilegia questões inéditas, evita repetir os dois últimos simulados quando o banco permite e diversifica os tópicos. A seleção interna de áreas de TI é didática;
          o edital fixa somente 10 questões de Conhecimentos Específicos no conjunto.</p>
      </div>

      {data.audit?.published_lessons!=null&&<section className="panel pad-lg stack">
        <h2>Qualidade e organização das aulas</h2>
        <p className="small muted">Todas as aulas publicadas podem ser lidas em seções ou em texto contínuo, com índice e revisão rápida quando há cartões cadastrados.</p>
        <div className="row spread wrap"><strong>{data.audit.guided_lessons??0} de {data.audit.published_lessons} com guia didático específico</strong><span className="small muted">{data.audit.published_lessons?Math.round(100*(data.audit.guided_lessons??0)/data.audit.published_lessons):0}%</span></div>
        <progress style={{width:'100%'}} max={Math.max(1,data.audit.published_lessons)} value={data.audit.guided_lessons??0} aria-label="Cobertura de guias didáticos específicos"/>
        <p className="small"><strong>{data.audit.source_checked_lessons??0}</strong> aulas com pontos específicos conferidos em fontes primárias. Isso não significa revisão integral.</p>
        <p className="tiny muted">Inclui {data.audit.adapted_lessons??0} guias adaptados de assuntos equivalentes com casos resolvidos próprios. Os demais têm introdução específica, analogia, método, exemplo, pegadinha e recuperação ativa. A contagem não certifica revisão factual de toda a teoria.</p>
      </section>}
      <div className="panel pad-lg stack">
        <h2>Seu progresso por matéria</h2>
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
                  background: 'var(--ink)' }} />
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

      <section className="panel pad-lg stack">
        <h2>Cobertura do banco de questões</h2>
        <p className="small muted">Meta de expansão: 5.000 questões individuais na trilha Birigui. Contagem do banco publicado, não inclui os cartões-resposta das provas oficiais nem exercícios de associação.</p>
        <div className="row spread wrap"><strong>{totalQuestions.toLocaleString('pt-BR')} / 5.000</strong><span>{Math.min(100,100*totalQuestions/5000).toFixed(1).replace('.',',')}%</span></div>
        <progress style={{width:'100%'}} max={5000} value={Math.min(totalQuestions,5000)} aria-label="Expansão do banco de questões"/>
        <p className="small muted">Restam {Math.max(0,5000-totalQuestions).toLocaleString('pt-BR')} questões para a meta quantitativa. A quantidade não equivale a domínio.</p>
        {data.audit?.readiness&&<><h3>Prontidão da trilha de estudo</h3><p><strong>{data.audit.readiness.structurally_ready?"Critérios estruturais iniciais atendidos":"Critérios estruturais ainda pendentes"}</strong></p><p className="small muted">{Object.values(data.audit.readiness.checks).filter(Boolean).length}/{Object.keys(data.audit.readiness.checks).length} verificações atendidas. {data.audit.readiness.notice}</p>{!data.audit.readiness.structurally_ready&&<p className="small">Pendências: {data.audit.readiness.blocking.map(k=>k.replace(/_/g," ")).join("; ")}.</p>}</>}
        {!!inventory.length&&<><h3>Oportunidades de reforço futuro</h3><p className="small muted">{inventory.filter(t=>t.questions<15).length} de {inventory.length} tópicos abaixo de 15 questões; faltam {editorialGap.toLocaleString('pt-BR')} itens para que cada tópico alcance a meta de expansão, que não é requisito para começar a estudar.</p>
        {rankedGaps.map(t=><div key={t.id} className="row spread wrap"><span><strong>{t.name}</strong><span className="tiny muted" style={{display:'block'}}>{t.subject} · {t.questions}/15 questões</span></span><a className="btn btn-sm" href={'#/topico/'+t.id+'?aba=aula'}>Estudar aula</a></div>)}</>}
      </section>

      <section className="panel pad-lg stack">
        <h2>Pratique com provas reais</h2>
        <p className="muted">Cinco cadernos oficiais da ACCESS, incluindo Apiaí/SP 2024. Consulte a cobertura de comentários em cada prova.</p>
        <div className="row wrap"><a className="btn btn-primary" href="#/questoes-access">Questões oficiais avulsas</a><a className="btn" href="#/provas-access">Escolher uma prova inteira</a></div>
      </section>

      <details className="panel pad-lg stack disclosure">
        <summary>Checklist do edital</summary>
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
      </details>

      {data.audit && <details className="panel pad-lg stack disclosure">
        <summary>Auditoria detalhada do edital</summary>
        <p className="small muted">{data.audit.notice}</p>
        <div className="row wrap" style={{ gap: 14 }}>
          <strong>{data.audit.total} subitens examinados</strong>
          <span className="chip mark">{data.audit.without_material} sem aula localizada por título</span>
          <span className="chip">{data.audit.needs_questions} para reforçar exercícios</span>{data.audit.facets_total!=null&&<span className="chip">{data.audit.facets_total} componentes detalhados · {data.audit.facets_without_lesson} sem aula localizada</span>}
        </div>
        {data.audit.sections.map(section => (
          <details key={section.name} className="panel pad">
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
                  {!!item.facets?.length&&<details><summary>Componentes específicos · {item.facets.filter(f=>!f.lessons).length} sem aula localizada</summary><div className="stack" style={{marginTop:8}}>{item.facets.map(f=><div key={f.name} className="small"><strong>{f.name}</strong> · {f.lessons} aulas · {f.questions} questões{!f.lessons&&<span className="chip mark">Revisar lacuna</span>}<div className="row wrap">{f.examples.map(t=><a key={t.id} href={'#/topico/'+t.id}>{t.name}</a>)}</div></div>)}</div></details>}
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
      </details>}

      {data.audit?.inventory&&<details className="panel pad-lg stack disclosure"><summary>Inventário de conteúdo e revisões</summary><p className="small muted">Meta de expansão futura: 15 questões por tópico. {data.audit.under_15} de {data.audit.inventory.length} tópicos têm menos de 15 questões cadastradas. O número não mede qualidade nem cobertura completa.</p>{data.audit.valid_questions!=null&&<p className="small muted">{data.audit.valid_questions} questões válidas · {data.audit.fully_reasoned_questions} com justificativas completas · {data.audit.incomplete_rationales} com comentários incompletos · {data.audit.invalid_questions} inválidas estruturalmente. A análise não verifica a veracidade das respostas.</p>}<div className="row wrap"><select className="select" aria-label="Matéria" value={inventorySubject} onChange={e=>setInventorySubject(e.target.value)}><option value="">Todas as matérias</option>{Array.from(new Set(data.audit.inventory.map(x=>x.subject))).sort().map(x=><option key={x}>{x}</option>)}</select><select className="select" aria-label="Filtro editorial" value={inventoryMode} onChange={e=>setInventoryMode(e.target.value)}><option value="weak">Menos de 15 questões</option><option value="reviewed">Revisões com fonte</option><option value="incomplete">Justificativas incompletas</option><option value="invalid">Questões inválidas</option><option value="all">Todos os tópicos</option></select></div><div className="stack">{data.audit.inventory.filter(x=>(!inventorySubject||x.subject===inventorySubject)&&(inventoryMode==="all"||inventoryMode==="weak"&&x.questions<15||inventoryMode==="reviewed"&&x.review||inventoryMode==="incomplete"&&x.reasoned<x.questions||inventoryMode==="invalid"&&(x.invalid_questions||0)>0)).map(x=><div key={x.id} className="row spread wrap" style={{borderBottom:"1px solid var(--line)",padding:"8px 0"}}><div><a href={"#/topico/"+x.id}><strong>{x.name}</strong></a><p className="small muted">{x.subject} · {x.questions} questões válidas · {x.reasoned} com quatro justificativas{(x.invalid_questions||0)>0&&` · ${x.invalid_questions} inválidas`}</p>{x.review?<a className="tiny" href={x.review.source} target="_blank" rel="noopener noreferrer">Revisão registrada em 01/12/2026 · {x.review.kind}</a>:<span className="tiny muted">Sem revisão registrada neste lote</span>}</div><a className="btn btn-sm" href={"#/topico/"+x.id+"?aba=questoes"}>Praticar</a></div>)}</div></details>}
      <details className="panel pad-lg stack disclosure">
        <summary>Documentos oficiais e fontes das provas</summary>
        <p className="small muted">Use o PDF original e marque as respostas no cartão digital. O Estuda corrige pelo gabarito oficial do tipo certo, incluindo as anulações.</p>
        <p className="small muted">Encontrei cadernos e gabaritos no portal da banca.
          Eles são de outros concursos, não o exame de Birigui. Os PDFs podem ter
          mais de um tipo de prova, outros conteúdos e números diferentes de alternativas.
          Confira sempre a versão definitiva e as anulações.</p>
        <div className="stack" style={{ gap: 12 }}>
          {ACCESS_PRIOR.map(item => {
            const link = '#/admin/prova?' + new URLSearchParams({
              prova_url: item.exam, gabarito_url: item.key, titulo: item.title,
              banca: 'Instituto ACCESS', ano: String(item.year), tempo: String(item.duration),
            }).toString()
            return <div key={item.title} className="panel pad stack" style={{ gap: 10 }}>
              <strong>{item.title}</strong>
              <p className="small muted">{item.note}</p>
              <div className="row wrap" style={{ gap: 12 }}>
                <a href={item.exam} target="_blank" rel="noopener noreferrer">Caderno oficial</a>
                <a href={item.key} target="_blank" rel="noopener noreferrer">Gabarito</a>
                {item.correction && <a href={item.correction} target="_blank" rel="noopener noreferrer">Reexame / anulação</a>}
                <a href={item.official} target="_blank" rel="noopener noreferrer">Publicações da banca</a>
              </div>
              {isAdmin && <a className="btn btn-primary" href={link}>
                Preparar simulado digital — revisar antes de publicar
              </a>}
            </div>
          })}
        </div>
      </details>

      <details className="panel pad-lg stack disclosure">
        <summary>Estratégia de preparação</summary>
        <p>Meta sugerida: <strong>36 ou mais acertos em 40</strong>,
          não apenas os 20 necessários para atingir a nota mínima. Nenhum resultado de treino
          garante colocação, que depende do desempenho dos demais candidatos.</p>
        <p className="small">Estude todos os quatro blocos toda semana; faça um diagnóstico inicial,
          revise os erros no dia seguinte e realize simulados completos regularmente.
          Na reta final, priorize os temas em que sua taxa de erro permanece mais alta.</p>
        <p className="small muted">{data.caveat}</p>
      </details>
    </div>
  )
}
