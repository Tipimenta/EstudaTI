export type LessonSection={title:string;markdown:string;kind:'base'|'example'|'trap'|'review'|'depth'|'theory'}

/** Divide somente em títulos Markdown de nível 1/2 fora de código.
 * Preserva a ordem e o conteúdo; não interpreta nem reescreve as fontes. */
export function splitLesson(body:string, detail=false):LessonSection[]{
  const sections:LessonSection[]=[]
  let lines:string[]=[],title='Introdução',fenced=false
  function flush(){
    const markdown=lines.join('\n')
    if(!markdown.trim())return
    const normal=title.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
    const kind= /aprofundamento|complemento|oficina/.test(normal)?'depth':
      /pegadinha|armadilha|erro comum|limites/.test(normal)?'trap':
      /exemplo|caso resolvido|questao.*comentada/.test(normal)?'example':
      /revis|retencao|verifica|fixacao|compreensao/.test(normal)?'review':
      /para que serve|conceito|fundamento|introducao|o que e/.test(normal)?'base':'theory'
    sections.push({title,markdown,kind})
  }
  for(const line of body.replace(/\r\n?/g,'\n').split('\n')){
    if(/^\s*```/.test(line)){fenced=!fenced;lines.push(line);continue}
    const h=!fenced&&line.match(detail?/^#{1,3}\s+(.+)$/:/^#{1,2}\s+(.+)$/)
    if(h){flush();lines=[];title=h[1].replace(/#+\s*$/,'').trim()}
    lines.push(line)
  }
  flush()
  return sections
}
