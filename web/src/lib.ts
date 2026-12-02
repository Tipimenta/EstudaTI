import { useCallback, useEffect, useRef, useState } from 'react'

// ---------------------------------------------------------------------------
// API
// ---------------------------------------------------------------------------
const TOKEN_KEY = 'estuda.token'

export function getToken(): string {
  try { return localStorage.getItem(TOKEN_KEY) || '' } catch { return '' }
}
export function setToken(t: string) {
  if (t !== getToken()) { clearReadCache(); try { localStorage.removeItem('estuda.offline.lessons.v1') } catch { /* sem armazenamento */ } }
  try { t ? localStorage.setItem(TOKEN_KEY, t) : localStorage.removeItem(TOKEN_KEY) } catch { /* sem armazenamento */ }
}

export class ApiError extends Error {
  status: number
  constructor(status: number, message: string) { super(message); this.status = status }
}

type Listener = () => void
const unauthorizedListeners = new Set<Listener>()
export function onUnauthorized(fn: Listener) { unauthorizedListeners.add(fn); return () => { unauthorizedListeners.delete(fn) } }

// Cache exclusivamente em memória, por sessão. Nunca armazena sessões de prova,
// sorteios de questões, respostas de IA, dados administrativos ou gabaritos.
type CacheEntry = { value: unknown; expires: number }
const readCache = new Map<string, CacheEntry>()
const pendingReads = new Map<string, Promise<unknown>>()
const changeListeners = new Set<Listener>()
let cacheEpoch = 0
function clearReadCache() { cacheEpoch++; readCache.clear(); pendingReads.clear() }
export function onStudyChange(fn: Listener) { changeListeners.add(fn); return () => { changeListeners.delete(fn) } }
function notifyChange() { clearReadCache(); changeListeners.forEach(fn => fn()) }
function ttl(path: string) {
  if (/^\/topics\/\d+(\/flashcards)?$/.test(path)) return 120_000
  if (['/today','/trail','/flashcards/library','/review/count','/filters'].includes(path)) return 60_000
  return 0
}
function cacheKey(path: string, token: string) { return token + '|' + path }
function cached<T>(path: string | null): T | null {
  if (!path || !ttl(path) || !getToken()) return null
  const key = cacheKey(path, getToken())
  const item = readCache.get(key)
  if (!item || item.expires <= Date.now()) { readCache.delete(key); return null }
  return item.value as T
}
type ApiOptions = { method?: string; body?: unknown; form?: FormData; fresh?: boolean }
async function requestApi<T>(path: string, opts: ApiOptions, token: string, method: string): Promise<T> {
  const headers: Record<string, string> = {}
  if (token) headers.Authorization = `Bearer ${token}`
  let body: BodyInit | undefined
  if (opts.form) body = opts.form
  else if (opts.body !== undefined) { headers['Content-Type'] = 'application/json'; body = JSON.stringify(opts.body) }
  let res: Response
  try { res = await fetch(`/api${path}`, { method, headers, body, cache: 'no-store' }) }
  catch { throw new ApiError(0, 'Sem conexão com o servidor. Verifique sua internet e tente de novo.') }
  let data: any = null
  try { data = await res.json() } catch { data = null }
  if (!res.ok) {
    if (res.status === 401 && token && token === getToken()) unauthorizedListeners.forEach(fn => fn())
    throw new ApiError(res.status, data?.error || `Erro ${res.status}.`)
  }
  return data as T
}

export async function api<T = any>(path: string, opts: ApiOptions = {}): Promise<T> {
  const token = getToken()
  const method = (opts.method || (opts.body !== undefined || opts.form ? 'POST' : 'GET')).toUpperCase()
  const duration = method === 'GET' && token ? ttl(path) : 0
  if (!duration) {
    const result = await requestApi<T>(path, opts, token, method)
    if (method !== 'GET' && token === getToken()) notifyChange()
    return result
  }
  const key = cacheKey(path, token)
  if (!opts.fresh) {
    const hit = cached<T>(path)
    if (hit !== null) return hit
  }
  const active = pendingReads.get(key)
  if (active) return active as Promise<T>
  const epoch = cacheEpoch
  const promise = requestApi<T>(path, opts, token, method).then(result => {
    if (epoch === cacheEpoch && token === getToken() && result !== null) {
      readCache.delete(key)
      readCache.set(key, { value: result, expires: Date.now() + duration })
      while (readCache.size > 32) { const oldest = readCache.keys().next().value; if (oldest !== undefined) readCache.delete(oldest); else break }
    }
    return result
  })
  pendingReads.set(key, promise)
  try { return await promise }
  finally { if (pendingReads.get(key) === promise) pendingReads.delete(key) }
}

// Pré-carrega somente conteúdo de leitura autorizado pelo cache, sem fila infinita.
export function prefetch(path: string) {
  if (!getToken() || !ttl(path) || cached(path) !== null) return
  const connection = (navigator as Navigator & {connection?: {saveData?: boolean; effectiveType?: string}}).connection
  if (connection?.saveData || ['slow-2g','2g'].includes(connection?.effectiveType || '')) return
  void api(path).catch(() => {})
}

/** Dados por rota: cache imediato na volta; recarregar explicitamente sempre consulta a API. */
export function useApi<T = any>(path: string | null, deps: unknown[] = []) {
  const [state, setState] = useState<{ path: string | null; data: T | null; error: string; loading: boolean }>(() => {
    const hit = cached<T>(path)
    return { path, data: hit, error: '', loading: !!path && hit === null }
  })
  const seq = useRef(0)
  const load = useCallback(async (fresh: boolean = false) => {
    const my = ++seq.current
    if (!path) { setState({ path, data: null, error: '', loading: false }); return }
    const hit = fresh ? null : cached<T>(path)
    if (hit !== null) { setState({ path, data: hit, error: '', loading: false }); return }
    setState(prev => ({ path, data: prev.path === path ? prev.data : null, error: '', loading: true }))
    try {
      const d = await api<T>(path, { fresh })
      if (my === seq.current) setState({ path, data: d, error: '', loading: false })
    } catch (e) {
      if (my === seq.current) setState(prev => ({ path, data: prev.path === path ? prev.data : null, error: (e as Error).message, loading: false }))
    }
  }, [path])
  const reload = useCallback(() => load(true), [load])
  useEffect(() => { void load(); return () => { seq.current++ } }, [load, ...deps])
  const setData = useCallback((value: T | null | ((prev: T | null) => T | null)) => {
    setState(prev => ({ ...prev, path, data: typeof value === 'function' ? (value as (p: T | null) => T | null)(prev.path === path ? prev.data : null) : value }))
  }, [path])
  const hit = state.path === path ? state.data : cached<T>(path)
  return { data: hit, error: state.path === path ? state.error : '', loading: state.path === path ? state.loading : !!path && hit === null, reload, setData }
}

// ---------------------------------------------------------------------------
// Roteador por hash (#/caminho). Funciona em qualquer hospedagem, sem configuração.
// ---------------------------------------------------------------------------
export function currentPath(): string {
  const h = window.location.hash.replace(/^#/, '')
  return h.startsWith('/') ? h : '/'
}
export function useRoute(): string {
  const [path, setPath] = useState(currentPath())
  useEffect(() => {
    const on = () => { setPath(currentPath()); window.scrollTo({ top: 0 }) }
    window.addEventListener('hashchange', on)
    return () => window.removeEventListener('hashchange', on)
  }, [])
  return path
}
export function go(path: string) { window.location.hash = path }
export function match(pattern: string, path: string): Record<string, string> | null {
  const p = pattern.split('/'), a = path.split('?')[0].split('/')
  if (p.length !== a.length) return null
  const out: Record<string, string> = {}
  for (let i = 0; i < p.length; i++) {
    if (p[i].startsWith(':')) out[p[i].slice(1)] = decodeURIComponent(a[i])
    else if (p[i] !== a[i]) return null
  }
  return out
}
export function queryParam(name: string): string {
  const q = currentPath().split('?')[1] || ''
  return new URLSearchParams(q).get(name) || ''
}

// ---------------------------------------------------------------------------
// Markdown seguro e sem dependências: todo HTML do texto é escapado antes de formatar.
// Suporta títulos, parágrafos, negrito, itálico, código, listas, citações, tabelas, links e linhas.
// ---------------------------------------------------------------------------
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

function inline(t: string): string {
  const codes: string[] = []
  let s = esc(t).replace(/`([^`]+)`/g, (_m, c) => { codes.push(c); return `\u0000${codes.length - 1}\u0000` })
  s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>')
  s = s.replace(/\*\*([^*]+?)\*\*/g, '<strong>$1</strong>').replace(/__([^_]+?)__/g, '<strong>$1</strong>')
  s = s.replace(/(^|[^*\w])\*([^*\s][^*]*?)\*(?!\w)/g, '$1<em>$2</em>')
  s = s.replace(/==([^=]+)==/g, '<mark>$1</mark>')
  return s.replace(/\u0000(\d+)\u0000/g, (_m, i) => `<code>${codes[Number(i)]}</code>`)
}

export function md(text: string): string {
  const lines = (text || '').replace(/\r\n?/g, '\n').split('\n')
  const out: string[] = []
  let i = 0
  const isTableSep = (l: string) => /^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$/.test(l)
  const cells = (l: string) => l.trim().replace(/^\||\|$/g, '').split('|').map(c => inline(c.trim()))
  while (i < lines.length) {
    const line = lines[i]
    if (!line.trim()) { i++; continue }
    const fence = line.match(/^\s*```/)
    if (fence) {
      const buf: string[] = []
      i++
      while (i < lines.length && !/^\s*```/.test(lines[i])) buf.push(lines[i++])
      i++
      out.push(`<pre><code>${esc(buf.join('\n'))}</code></pre>`)
      continue
    }
    const h = line.match(/^(#{1,6})\s+(.*)$/)
    if (h) { const n = Math.min(4, Math.max(2, h[1].length)); out.push(`<h${n}>${inline(h[2].replace(/#+\s*$/, ''))}</h${n}>`); i++; continue }
    if (/^\s*(?:-{3,}|\*{3,}|_{3,})\s*$/.test(line)) { out.push('<hr>'); i++; continue }
    if (line.includes('|') && i + 1 < lines.length && isTableSep(lines[i + 1])) {
      const head = cells(line)
      i += 2
      const rows: string[][] = []
      while (i < lines.length && lines[i].includes('|') && lines[i].trim()) rows.push(cells(lines[i++]))
      out.push(`<table><thead><tr>${head.map(c => `<th>${c}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table>`)
      continue
    }
    if (/^\s*>/.test(line)) {
      const buf: string[] = []
      while (i < lines.length && /^\s*>/.test(lines[i])) buf.push(lines[i++].replace(/^\s*>\s?/, ''))
      out.push(`<blockquote>${md(buf.join('\n'))}</blockquote>`)
      continue
    }
    const li = line.match(/^\s*([-*+]|\d+[.)])\s+(.*)$/)
    if (li) {
      const ordered = /\d/.test(li[1])
      const items: string[] = []
      while (i < lines.length) {
        const m = lines[i].match(/^\s*([-*+]|\d+[.)])\s+(.*)$/)
        if (m && /\d/.test(m[1]) === ordered) { items.push(m[2]); i++ }
        else if (lines[i].trim() && /^\s{2,}\S/.test(lines[i]) && items.length) { items[items.length - 1] += ' ' + lines[i].trim(); i++ }
        else break
      }
      const tag = ordered ? 'ol' : 'ul'
      out.push(`<${tag}>${items.map(t => `<li>${inline(t)}</li>`).join('')}</${tag}>`)
      continue
    }
    const buf: string[] = []
    while (i < lines.length && lines[i].trim() && !/^(#{1,6}\s|\s*```|\s*>|\s*([-*+]|\d+[.)])\s)/.test(lines[i])) buf.push(lines[i++])
    if (!buf.length) { buf.push(lines[i++]) }
    out.push(`<p>${buf.map(inline).join('<br>')}</p>`)
  }
  return out.join('\n')
}

// ---------------------------------------------------------------------------
// Formatação
// ---------------------------------------------------------------------------
export const pct = (v: number | null | undefined) => (v === null || v === undefined ? '—' : `${Math.round(v * 100)}%`)
export function plural(n: number, one: string, many: string) { return `${n} ${n === 1 ? one : many}` }
export function fmtDate(iso?: string | null) {
  if (!iso) return ''
  const d = new Date(iso.length === 10 ? iso + 'T12:00:00' : iso)
  return d.toLocaleDateString('pt-BR', { day: '2-digit', month: 'short', year: 'numeric' })
}
export function fmtMinutes(m: number) {
  if (!m) return '0 min'
  const h = Math.floor(m / 60), r = m % 60
  return h ? `${h} h${r ? ` ${r} min` : ''}` : `${r} min`
}
export const LETTERS = ['A', 'B', 'C', 'D', 'E']
export const STATUS_LABEL: Record<string, string> = {
  novo: 'Não iniciado', estudando: 'Estudando', dominado: 'Dominado', reforco: 'Precisa de reforço',
}
