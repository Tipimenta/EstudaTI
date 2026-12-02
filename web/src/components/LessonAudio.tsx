import { useEffect, useRef, useState } from 'react'

export function LessonAudio({ text, getText }: {text:string;getText?:()=>string}) {
  const supported=typeof window!=='undefined' && 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window
  const [status,setStatus]=useState<'idle'|'playing'|'paused'>('idle')
  const [rate,setRate]=useState(1)
  const [error,setError]=useState('')
  const [position,setPosition]=useState(0)
  const generation=useRef(0)
  const utterance=useRef<SpeechSynthesisUtterance|null>(null)
  function stop(){generation.current++;if(supported)window.speechSynthesis.cancel();utterance.current=null;setStatus('idle');setPosition(0)}
  useEffect(()=>{return()=>{generation.current++;if(supported)window.speechSynthesis.cancel();utterance.current=null}},[text,supported])
  function start(){
    if(!supported)return
    stop();setError('')
    const value=(getText?.()||text.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/[#*_]/g,'')).trim()
    if(!value){setError('Não há texto para narrar.');return}
    const chunks:string[]=[]
    for(const paragraph of value.split(/\n+/)){
      let remaining=paragraph.trim()
      while(remaining.length>350){let n=remaining.lastIndexOf(' ',350);if(n<1)n=350;chunks.push(remaining.slice(0,n));remaining=remaining.slice(n).trim()}
      if(remaining)chunks.push(remaining)
    }
    const gen=generation.current
    const synth=window.speechSynthesis
    const voices=synth.getVoices()
    const voice=voices.find(v=>v.lang.toLowerCase()==='pt-br'&&v.localService)||voices.find(v=>v.lang.toLowerCase()==='pt-br')||voices.find(v=>v.lang.toLowerCase().startsWith('pt'))
    function speak(i:number){
      if(gen!==generation.current)return
      if(i>=chunks.length){setStatus('idle');setPosition(100);utterance.current=null;return}
      const u=new SpeechSynthesisUtterance(chunks[i]);u.lang='pt-BR';u.rate=rate;if(voice)u.voice=voice
      utterance.current=u
      u.onend=()=>{if(gen===generation.current)speak(i+1)}
      u.onerror=()=>{if(gen===generation.current){setStatus('idle');setError('A voz não está disponível. Confira as configurações de leitura do aparelho.');utterance.current=null}}
      setPosition(Math.round(i/chunks.length*100));synth.speak(u)
    }
    synth.resume();setStatus('playing');speak(0)
  }
  if(!supported)return <p className="small muted">Seu navegador não disponibiliza leitura em voz alta.</p>
  return <section className="panel pad stack" aria-label="Narração da aula" style={{marginBottom:12}}>
    <div className="row wrap spread"><strong>🔊 Ouvir aula</strong><label className="small">Velocidade <select className="select" value={rate} disabled={status!=='idle'} onChange={e=>setRate(Number(e.target.value))}><option value={0.8}>0,8×</option><option value={1}>1×</option><option value={1.2}>1,2×</option><option value={1.5}>1,5×</option></select></label></div>
    <div className="row wrap">{status==='idle'?<button className="btn btn-primary btn-sm" onClick={start}>▶ Ouvir aula</button>:<><button className="btn btn-sm" onClick={()=>{if(status==='playing'){window.speechSynthesis.pause();setStatus('paused')}else{window.speechSynthesis.resume();setStatus('playing')}}}>{status==='playing'?'Pausar':'Continuar'}</button><button className="btn btn-sm" onClick={stop}>Parar</button></>}</div>
    {status!=='idle'&&<p className="small muted" aria-live="polite">Narração: {position}%</p>}
    {error&&<p className="small muted" role="alert">{error}</p>}
    <p className="tiny muted">Voz do navegador ou aparelho, em português quando disponível. Pode depender das configurações e da conexão.</p>
  </section>
}
