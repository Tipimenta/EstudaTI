// Conteúdo publicado, salvo explicitamente neste navegador. Nenhum dado de desempenho.
export const OFFLINE_KEY='estuda.offline.lessons.v1'
export type OfflineLesson={id:number;name:string;subject:string;body:string;summary:string;minutes:number}
export function saveOfflineLesson(lesson:OfflineLesson) {
  const list:OfflineLesson[]=JSON.parse(localStorage.getItem(OFFLINE_KEY)||'[]')
  const item={id:lesson.id,name:lesson.name,subject:lesson.subject,body:lesson.body,summary:lesson.summary,minutes:lesson.minutes}
  const next=[item,...list.filter(l=>l.id!==item.id)]
  if(next.length>30)throw new Error('Limite de 30 aulas offline. Remova uma aula na biblioteca offline.')
  localStorage.setItem(OFFLINE_KEY,JSON.stringify(next))
}
