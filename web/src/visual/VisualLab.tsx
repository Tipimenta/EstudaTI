import {useState,useEffect,type ReactNode} from 'react'
import type {VisualResource} from './catalog'
import {raidCapacity,subnet,percentPrice,truth,linear,excelRef,joins,linuxMode,groupTickets,recoveryTargets,quadratic,progression,availability,counting,routeChoices} from './model'
const fmt=(n:number)=>n.toLocaleString('pt-BR',{maximumFractionDigits:3})
function Range({label,value,min,max,step=1,onChange}:{label:string;value:number;min:number;max:number;step?:number;onChange:(v:number)=>void}){
 return <label className="visual-range"><span>{label}<strong>{fmt(value)}</strong></span><input type="range" min={min} max={max} step={step} value={value} onChange={e=>onChange(Number(e.target.value))}/></label>
}
function Choice({values,value,onChange,label}:{values:string[];value:string;onChange:(v:string)=>void;label:string}){
 return <div className="visual-choice" role="group" aria-label={label}>{values.map(v=><button key={v} type="button" className="btn btn-sm" aria-pressed={value===v} onClick={()=>onChange(v)}>{v}</button>)}</div>
}
function Result({children}:{children:ReactNode}){return <div className="visual-result" aria-live="polite">{children}</div>}
function Note({children}:{children:ReactNode}){return <p className="small muted visual-note">{children}</p>}
function Stage({children,label}:{children:ReactNode;label:string}){return <svg className="visual-stage" viewBox="0 0 340 220" role="img" aria-label={label}>{children}</svg>}
// Cenas específicas para processos e estruturas. As legendas complementam
// o desenho, e o controle de etapas permanece acessível por teclado.
function ProcessScene({r,i}:{r:VisualResource;i:number}){
 const id=r.id,labels=r.steps?.map(x=>x[0])||[]
 const box=(x:number,y:number,w:number,h:number,label:string,active:boolean)=><g><rect x={x} y={y} width={w} height={h} rx="8" className={active?'v-blue':'v-fill'}/><text x={x+w/2} y={y+h/2+4} textAnchor="middle" className={active?'v-white':''}>{label}</text></g>
 const arrow=(x:number,y:number,xx:number,yy:number,active:boolean)=>{
  const ang=Math.atan2(yy-y,xx-x),a=ang+.5,b=ang-.5
  return <g className={active?'v-blue-line':'v-line'} strokeWidth={active?3:1.5}><path d={'M'+x+' '+y+'L'+xx+' '+yy}/><path d={'M'+(xx-9*Math.cos(a))+' '+(yy-9*Math.sin(a))+'L'+xx+' '+yy+'L'+(xx-9*Math.cos(b))+' '+(yy-9*Math.sin(b))}/></g>
 }
 if(id==='dhcp'){
  return <Stage label={'DHCP '+labels[i]}>{box(8,12,104,40,'Cliente',i%2===0)}{box(228,12,104,40,'Servidor',i%2===1)}<path d="M60 54V211M280 54V211" className="v-dashed"/>{labels.map((label,n)=>{const from=n%2===0?60:280,to=n%2===0?280:60,y=70+n*39;return <g key={n} opacity={n<=i?1:.18}>{arrow(from,y,to,y+12,n===i)}<rect x="127" y={y-9} width="86" height="23" rx="6" className={n===i?'v-blue':'v-fill'}/><text x="170" y={y+7} textAnchor="middle" className={n===i?'v-white':''}>{label}</text></g>})}</Stage>
 }
 if(id==='memory'){
  const widths=[90,140,200,280],names=['Registradores','Cache','RAM','SSD / HD']
  return <Stage label={'Hierarquia de memória: '+names[i]}>{widths.map((w,n)=><g key={n}><rect x={170-w/2} y={12+n*43} width={w} height="34" rx="5" className={n===i?'v-blue':'v-fill'}/><text x="170" y={34+n*43} textAnchor="middle" className={n===i?'v-white':''}>{names[n]}</text></g>)}<text x="15" y="207">Mais capacidade em geral ↓</text></Stage>
 }
 if(id==='ethernet'){
  const widths=[62,62,48,91,43],names=['Destino','Origem','Tipo','Dados','FCS'];let x=17
  return <Stage label={'Campos do quadro Ethernet: '+labels[i]}>{widths.map((w,n)=>{const start=x;x+=w;return <g key={n}><rect x={start} y="78" width={w-2} height="57" rx="3" className={n===i?'v-blue':'v-fill'}/><text x={start+w/2} y="109" textAnchor="middle" className={n===i?'v-white':''}>{names[n]}</text>{n===i&&<path d={'M'+(start+w/2)+' 141V169'} className="v-blue-line" strokeWidth="2"/>}</g>})}<text x="170" y="193" textAnchor="middle">Esquema dos campos, fora de escala</text></Stage>
 }
 if(id==='dns'){
  const nodes=['Navegador','Resolvedor','DNS autoritativo','Endereço IP']
  return <Stage label={'Esquema '+r.title+' — '+labels[i]}>{arrow(125,48,215,48,i===1)}{arrow(273,72,273,148,i===2)}{arrow(215,171,125,171,i===3)}{arrow(67,148,67,72,i===0)}{box(8,24,118,48,nodes[0],i===0)}{box(214,24,118,48,nodes[1],i===1)}{box(214,148,118,48,nodes[2],i===2)}{box(8,148,118,48,nodes[3],i===3)}<text x="170" y="113" textAnchor="middle">Relações conceituais</text></Stage>
 }
 if(id==='backup'){
  return <Stage label="Linha do tempo de recuperação"><path d="M30 112H310" className="v-line" strokeWidth="2"/>{['Cópia','Falha','Restauro','Validação'].map((v,n)=><g key={n}><circle cx={40+n*85} cy="112" r={i===n?11:7} className={i===n?'v-blue':'v-fill'}/><text x={40+n*85} y="89" textAnchor="middle">{v}</text></g>)}<path d="M40 146H125M125 146H295" className="v-dashed"/><path d="M40 140V152 M125 140V152 M295 140V152" className="v-line"/><text x="82" y="168" textAnchor="middle">Perda em tempo</text><text x="211" y="168" textAnchor="middle">Tempo de recuperação</text><text x="170" y="204" textAnchor="middle">Compare com RPO e RTO definidos</text></Stage>
 }
 if(id==='transaction'){
  return <Stage label="Transferência de 100 unidades entre contas, exemplo de transação">{box(12,30,130,44,'Conta A',i===1)}{box(198,30,130,44,'Conta B',i===2)}{arrow(142,52,198,52,i===1||i===2)}<text x="77" y="105" textAnchor="middle" fontSize="16">{i===0?'500':i===3?'400 / 500':'400'}</text><text x="263" y="105" textAnchor="middle" fontSize="16">{i<2?'200':i===3?'300 / 200':'300'}</text><text x="170" y="137" textAnchor="middle">{i===0?'BEGIN':i===1?'Débito pendente':i===2?'Crédito pendente':'COMMIT / ROLLBACK'}</text><text x="170" y="174" textAnchor="middle">{i===3?'Confirma ambos ou desfaz ambos':'Alterações da transação ainda não confirmadas'}</text></Stage>
 }
 if(id==='crypto'||id==='signature'||id==='http'){
  const a=id==='crypto'?['Texto claro','Cifrar','Texto cifrado','Decifrar']:id==='signature'?['Mensagem','Assinar','Assinatura','Verificar']:['Cliente','Processar','Resposta','Cliente']
  return <Stage label={r.title+' etapa '+(i+1)}>{box(8,24,115,48,a[0],i===0)}{box(217,24,115,48,a[1],i===1)}{box(217,148,115,48,a[2],i===2)}{box(8,148,115,48,a[3],i===3)}{arrow(123,48,217,48,i===1)}{arrow(275,72,275,148,i===2)}{arrow(217,172,123,172,i===3)}<text x="170" y="115" textAnchor="middle">{id==='crypto'?'Chave simétrica':id==='signature'?'Chaves privada e pública':'Método e status HTTP'}</text></Stage>
 }
 if(id==='climate'){
  return <Stage label={'Clima: '+labels[i]}>{box(8,12,130,43,'Emissões',i===0)}{box(202,12,130,43,'Aquecimento',i===1)}{arrow(138,33,202,33,i===1)}{box(8,150,130,43,'Mitigação',i===2)}{box(202,150,130,43,'Adaptação',i===3)}{arrow(73,150,73,55,i===2)}{arrow(267,55,267,150,i===3)}<text x="170" y="101" textAnchor="middle">Causas e impactos</text></Stage>
 }
 return null
}
function Deck({r}:{r:VisualResource}){
 const steps=r.steps||[],[i,setI]=useState(0),[playing,setPlaying]=useState(false)
 const motion=r.kind==='animacao'
 useEffect(()=>{if(!playing)return;const timer=setTimeout(()=>{if(i<steps.length-1)setI(i+1);else setPlaying(false)},2400);return()=>clearTimeout(timer)},[playing,i,steps.length])
 return <div className="stack"><ProcessScene r={r} i={i}/><div className={'visual-deck '+(r.kind==='timeline'?'visual-timeline':'')} role="group" aria-label="Etapas ou conceitos">{steps.map(([title],n)=><button key={n} type="button" aria-pressed={n===i} className={'visual-node '+(n===i?'active':'')} onClick={()=>{setPlaying(false);setI(n)}}><span>{r.kind==='timeline'?'':String(n+1).padStart(2,'0')}</span><strong>{title}</strong></button>)}</div>
 <Result><strong>{steps[i]?.[0]}</strong><p>{steps[i]?.[1]}</p></Result>
 <div className="row wrap"><button className="btn btn-sm" disabled={i===0} onClick={()=>{setPlaying(false);setI(i-1)}}>Anterior</button><button className="btn btn-sm" onClick={()=>{setPlaying(false);setI((i+1)%steps.length)}}>{i===steps.length-1?'Reiniciar':'Próximo'}</button>{motion&&<button className="btn btn-sm" onClick={()=>{if(!playing&&i===steps.length-1)setI(0);setPlaying(!playing)}}>{playing?'Pausar':'Reproduzir'}</button>}<span className="small muted">{i+1}/{steps.length}</span></div><Note>{r.tip}</Note></div>
}
function TCP(){
 const [i,setI]=useState(0),[playing,setPlaying]=useState(false)
 const labels=['SYN','SYN + ACK','ACK'],desc=['Cliente envia SYN para iniciar a sincronização.','Servidor confirma o SYN do cliente e envia seu SYN.','Cliente confirma o SYN do servidor. A conexão está estabelecida após o recebimento do ACK.']
 useEffect(()=>{if(!playing)return;const t=setTimeout(()=>{if(i<2)setI(i+1);else setPlaying(false)},2200);return()=>clearTimeout(t)},[i,playing])
 return <div className="stack"><Stage label={'Handshake TCP, passo '+(i+1)}><rect x="12" y="8" width="88" height="42" rx="9" className="v-fill"/><rect x="240" y="8" width="88" height="42" rx="9" className="v-fill"/><text x="56" y="34" textAnchor="middle">Cliente</text><text x="284" y="34" textAnchor="middle">Servidor</text><path d="M56 52V202 M284 52V202" className="v-dashed"/>{labels.map((s,n)=>{const rev=n===1,x=rev?280:60,x2=rev?60:280,y=70+n*48;return <g key={s} opacity={n<=i?1:.18}><path d={'M'+x+' '+y+' L'+x2+' '+(y+18)} className={n===i?'v-blue-line':'v-line'} strokeWidth="2.5"/><path d={rev?'M72 '+(y+10)+'L60 '+(y+18)+'L73 '+(y+21):'M268 '+(y+10)+'L280 '+(y+18)+'L267 '+(y+21)} className="v-blue-line" strokeWidth="2.5"/><rect x="122" y={y-8} width="96" height="24" rx="6" className={n===i?'v-blue':'v-fill'}/><text x="170" y={y+8} textAnchor="middle" className={n===i?'v-white':''}>{s}</text>{i===n&&<circle key={i} cx={x} cy={y} r="5" className="v-packet" style={{'--dx':(x2-x)+'px'} as React.CSSProperties}/>}</g>})}</Stage><Result><strong>{labels[i]}</strong><p>{desc[i]}</p></Result><div className="row wrap"><button className="btn btn-sm" disabled={i===0} onClick={()=>{setPlaying(false);setI(i-1)}}>Anterior</button><button className="btn btn-sm" onClick={()=>{setPlaying(false);setI((i+1)%3)}}>{i===2?'Reiniciar':'Próximo passo'}</button><button className="btn btn-sm" onClick={()=>{if(!playing&&i===2)setI(0);setPlaying(!playing)}}>{playing?'Pausar':'Reproduzir'}</button></div><Note>O handshake sincroniza números de sequência. ACK confirma recebimento; não confunda com criptografia.</Note></div>
}
function Raid(){
 const [level,setLevel]=useState<0|1|5|6>(5),[disks,setDisks]=useState(4),[cap,setCap]=useState(2),[failed,setFailed]=useState(0)
 const r=raidCapacity(level,disks,cap)
 return <div className="stack"><Choice label="Nível RAID" values={['RAID 0','RAID 1','RAID 5','RAID 6']} value={'RAID '+level} onChange={s=>{const l=Number(s.slice(-1)) as 0|1|5|6;setLevel(l);setDisks(Math.max(disks,l===6?4:l===5?3:2));setFailed(0)}}/><Range label="Discos" value={disks} min={level===6?4:level===5?3:2} max={8} onChange={v=>{setDisks(v);setFailed(0)}}/><Range label="Capacidade por disco (TB)" value={cap} min={1} max={8} onChange={setCap}/><div className="visual-disks">{Array.from({length:disks},(_,i)=><div key={i} className={'visual-disk '+(i<failed?'failed':'')}><span className="disk-platter"/><strong>{cap} TB</strong><small>{i<failed?'Falhou':'Ativo'}</small></div>)}</div><Range label="Simular discos com falha" value={failed} min={0} max={disks} onChange={setFailed}/><Result><div className="visual-metrics"><div>Bruta<strong>{r.raw} TB</strong></div><div>Útil teórica<strong>{r.usable} TB</strong></div><div>Falhas toleradas<strong>{r.tolerance}</strong></div></div><p>{failed>r.tolerance?'Conjunto sem redundância suficiente para essas falhas.':failed?'Conjunto degradado, dentro da tolerância teórica.':'Todos os discos ativos.'}</p></Result><Note>Discos iguais, RAID 1 com espelhamento integral. RAID 5/6 têm paridade distribuída, não discos exclusivos. RAID não substitui backup.</Note></div>
}
function Subnet(){
 const [prefix,setPrefix]=useState(26),[host,setHost]=useState(70),r=subnet(prefix,host),bits=host.toString(2).padStart(8,'0')
 return <div className="stack"><Range label="Prefixo CIDR" value={prefix} min={24} max={30} onChange={setPrefix}/><Range label="Último octeto do IP" value={host} min={0} max={255} onChange={setHost}/><div className="visual-bits">{bits.split('').map((v,i)=><span className={i<prefix-24?'network':'host'} key={i}>{v}</span>)}</div><Note>Azul: bits de rede no último octeto. Verde: bits de host. Os três primeiros octetos são fixos.</Note><div className="visual-segments">{Array.from({length:256/r.size},(_,i)=><span key={i} className={i*r.size===r.network?'selected':''} title={String(i*r.size)} />)}</div><Result><strong>192.168.1.{host}/{prefix}</strong><div className="visual-metrics"><div>Rede<strong>.{r.network}</strong></div><div>Broadcast<strong>.{r.broadcast}</strong></div><div>Hosts utilizáveis<strong>{r.usable}</strong></div></div><p>Máscara 255.255.255.{r.mask} · faixa de hosts .{r.first} a .{r.last}</p><p>{host===r.network?'Este endereço é o de rede.':host===r.broadcast?'Este endereço é o de broadcast.':'O IP pertence à faixa utilizável.'}</p></Result></div>
}
function Join(){
 const [kind,setKind]=useState<'inner'|'left'>('inner'),result=joins(kind)
 return <div className="stack"><Choice label="Tipo de JOIN" values={['INNER JOIN','LEFT JOIN']} value={kind.toUpperCase()+' JOIN'} onChange={v=>setKind(v==='LEFT JOIN'?'left':'inner')}/><div className="visual-two"><table className="visual-table"><caption>Clientes</caption><thead><tr><th>ID</th><th>Nome</th></tr></thead><tbody>{[[1,'Ana'],[2,'Bruno'],[3,'Caio']].map(([id,n])=><tr key={id}><td>{id}</td><td>{n}</td></tr>)}</tbody></table><table className="visual-table"><caption>Pedidos</caption><thead><tr><th>Cliente</th><th>Pedido</th></tr></thead><tbody>{[[1,'A10'],[1,'A11'],[3,'A12']].map(([id,n])=><tr key={n}><td>{id}</td><td>{n}</td></tr>)}</tbody></table></div><Result><strong>Resultado · {result.length} linhas</strong><table className="visual-table"><thead><tr><th>Cliente</th><th>Pedido</th></tr></thead><tbody>{result.map((r,i)=><tr key={i}><td>{r.name}</td><td>{r.order}</td></tr>)}</tbody></table></Result><Note>INNER mantém correspondências. LEFT conserva clientes sem pedido (NULL). Ana tem dois pedidos: aparecem duas linhas.</Note></div>
}
function Fraction(){
 const [den,setDen]=useState(8),[num,setNum]=useState(3)
 return <div className="stack"><Range label="Denominador (partes iguais)" value={den} min={2} max={12} onChange={v=>{setDen(v);setNum(Math.min(num,v))}}/><Range label="Numerador (partes escolhidas)" value={num} min={0} max={den} onChange={setNum}/><Stage label={num+' de '+den+' partes selecionadas'}>{Array.from({length:den},(_,i)=>{const a=i*2*Math.PI/den-Math.PI/2,b=(i+1)*2*Math.PI/den-Math.PI/2;return <path key={i} d={'M170 110 L'+(170+90*Math.cos(a))+' '+(110+90*Math.sin(a))+' A90 90 0 0 1 '+(170+90*Math.cos(b))+' '+(110+90*Math.sin(b))+' Z'} className={i<num?'v-blue':'v-fill'} stroke="var(--surface)" strokeWidth="2"/>})}</Stage><Result><div className="visual-metrics"><div>Fração<strong>{num}/{den}</strong></div><div>Decimal<strong>{fmt(num/den)}</strong></div><div>Percentual<strong>{fmt(num/den*100)}%</strong></div></div></Result><Note>As partes precisam ter o mesmo tamanho. Decimais periódicos são exibidos arredondados.</Note></div>
}
function Percent(){
 const [base,setBase]=useState(100),[change,setChange]=useState(10),[second,setSecond]=useState(-10),r=percentPrice(base,change,second),max=Math.max(base,r.first,r.final)
 return <div className="stack"><Range label="Preço inicial (R$)" min={50} max={500} step={10} value={base} onChange={setBase}/><Range label="Primeira variação (%)" min={-50} max={50} value={change} onChange={setChange}/><Range label="Segunda variação (%)" min={-50} max={50} value={second} onChange={setSecond}/><div className="visual-bars">{[['Inicial',base],['Após a 1ª',r.first],['Após a 2ª',r.final]].map(([s,v])=><div key={s}><span>{s}</span><div><i style={{width:Number(v)/max*100+'%'}}/></div><strong>R$ {fmt(Number(v))}</strong></div>)}</div><Result>Resultado: <strong>R$ {fmt(r.final)}</strong><p>Variação total: {fmt((r.final/base-1)*100)}%</p></Result><Note>A segunda variação incide sobre o novo preço, não sobre o original. +10% e −10% resultam em −1%.</Note></div>
}
function Equation(){
 const [a,setA]=useState(3),[b,setB]=useState(5),[x,setX]=useState(4),[step,setStep]=useState(0),c=a*x+b
 const lines=[a+'x + '+b+' = '+c,a+'x = '+(c-b),'x = '+(c-b)+' ÷ '+a+' = '+linear(a,b,c)]
 return <div className="stack"><Range label="Coeficiente de x" min={1} max={6} value={a} onChange={v=>{setA(v);setStep(0)}}/><Range label="Constante somada" min={0} max={12} value={b} onChange={v=>{setB(v);setStep(0)}}/><Range label="Valor usado para montar o exemplo" min={1} max={10} value={x} onChange={v=>{setX(v);setStep(0)}}/><Stage label="Balança em equilíbrio"><path d="M170 75V190 M130 190H210 M55 65H285 M55 65V110 M285 65V110" className="v-line" strokeWidth="4"/><rect x="10" y="110" width="90" height="43" rx="7" className="v-blue"/><rect x="240" y="110" width="90" height="43" rx="7" className="v-green"/><text x="55" y="136" className="v-white" textAnchor="middle">{step===0?a+'x+'+b:step===1?a+'x':'x'}</text><text x="285" y="136" className="v-white" textAnchor="middle">{step===0?c:step===1?c-b:x}</text></Stage><Result><strong>{lines[step]}</strong><p>{['Equação inicial: os dois lados têm o mesmo valor.','Subtraia '+b+' dos dois lados.','Divida os dois lados por '+a+'.'][step]}</p></Result><button className="btn" onClick={()=>setStep((step+1)%3)}>{step===2?'Reiniciar':'Aplicar próxima operação'}</button><Note>Para preservar a igualdade, aplique a mesma operação aos dois membros.</Note></div>
}
function Geometry(){
 const [w,setW]=useState(6),[h,setH]=useState(4),[shape,setShape]=useState('Retângulo'),scale=150/Math.max(w,h),W=w*scale,H=h*scale
 return <div className="stack"><Choice label="Figura" values={['Retângulo','Triângulo retângulo']} value={shape} onChange={setShape}/><Range label="Base (cm)" value={w} min={1} max={12} onChange={setW}/><Range label="Altura (cm)" value={h} min={1} max={12} onChange={setH}/><Stage label={shape+' de base '+w+' e altura '+h}>{shape==='Retângulo'?<rect x={170-W/2} y={100-H/2} width={W} height={H} className="v-blue-soft" stroke="var(--ink)" strokeWidth="2"/>:<polygon points={(170-W/2)+','+(100-H/2)+' '+(170-W/2)+','+(100+H/2)+' '+(170+W/2)+','+(100+H/2)} className="v-blue-soft" stroke="var(--ink)" strokeWidth="2"/>}<text x="170" y={120+H/2} textAnchor="middle">{w} cm</text><text x={150-W/2} y="105" textAnchor="end">{h} cm</text></Stage><Result><div className="visual-metrics"><div>Área<strong>{fmt(w*h/(shape==='Retângulo'?1:2))} cm²</strong></div><div>Perímetro<strong>{fmt(shape==='Retângulo'?2*(w+h):w+h+Math.hypot(w,h))} cm</strong></div></div></Result><Note>Área mede superfície; perímetro mede contorno. A altura do triângulo é perpendicular à base.</Note></div>
}
function Pythagoras(){
 const [a,setA]=useState(3),[b,setB]=useState(4),c=Math.hypot(a,b),scale=140/Math.max(a,b)
 return <div className="stack"><Range label="Cateto a" value={a} min={1} max={12} onChange={setA}/><Range label="Cateto b" value={b} min={1} max={12} onChange={setB}/><Stage label="Triângulo retângulo"><polygon points={'60,175 '+(60+a*scale)+',175 60,'+(175-b*scale)} className="v-blue-soft" stroke="var(--ink)" strokeWidth="2"/><path d="M60 162H73V175" className="v-line"/><text x={60+a*scale/2} y="196" textAnchor="middle">a = {a}</text><text x="50" y={175-b*scale/2} textAnchor="end">b = {b}</text><text x="235" y="75">c = {fmt(c)}</text></Stage><Result><strong>c² = {a}² + {b}² = {a*a+b*b}</strong><p>c = √{a*a+b*b} ≈ {fmt(c)}</p></Result><Note>O teorema de Pitágoras é válido para triângulos retângulos; c é o lado oposto ao ângulo reto.</Note></div>
}
function Truth(){
 const [p,setP]=useState(true),[q,setQ]=useState(false),t=truth(p,q)
 const entries=[['P ∧ Q',t.and],['P ∨ Q',t.or],['P → Q',t.imp],['P ↔ Q',t.iff],['¬P',!p],['¬Q → ¬P',t.contra]] as const
 return <div className="stack"><div className="visual-two"><div><strong>P</strong><Choice label="P" values={['V','F']} value={p?'V':'F'} onChange={v=>setP(v==='V')}/></div><div><strong>Q</strong><Choice label="Q" values={['V','F']} value={q?'V':'F'} onChange={v=>setQ(v==='V')}/></div></div><div className="visual-truth">{entries.map(([s,v])=><div key={s}><span>{s}</span><strong className={v?'v-true':'v-false'}>{v?'Verdadeiro':'Falso'}</strong></div>)}</div><Note>P → Q só é falso quando P é verdadeiro e Q falso. A contrapositiva tem o mesmo valor lógico da implicação.</Note></div>
}
function Venn(){
 const [op,setOp]=useState('União'),regions=op==='União'?[true,true,true]:op==='Interseção'?[false,true,false]:[true,false,false]
 return <div className="stack"><Choice label="Operação" values={['União','Interseção','A menos B']} value={op} onChange={setOp}/><Stage label={op+' dos conjuntos A e B'}><defs><clipPath id="venn-b"><circle cx="215" cy="106" r="84"/></clipPath><mask id="venn-aonly"><rect width="340" height="220" fill="white"/><circle cx="215" cy="106" r="84" fill="black"/></mask><mask id="venn-bonly"><rect width="340" height="220" fill="white"/><circle cx="125" cy="106" r="84" fill="black"/></mask></defs><circle cx="125" cy="106" r="84" className={regions[0]?'v-blue-soft':'v-fill'} mask="url(#venn-aonly)"/><circle cx="215" cy="106" r="84" className={regions[2]?'v-blue-soft':'v-fill'} mask="url(#venn-bonly)"/><circle cx="125" cy="106" r="84" className={regions[1]?'v-blue-soft':'v-fill'} clipPath="url(#venn-b)"/><circle cx="125" cy="106" r="84" className="v-line"/><circle cx="215" cy="106" r="84" className="v-line"/><text x="85" y="45">A</text><text x="245" y="45">B</text><text x="90" y="110" textAnchor="middle">1, 2</text><text x="170" y="110" textAnchor="middle">3</text><text x="250" y="110" textAnchor="middle">4, 5</text></Stage><Result><strong>{op==='União'?'A ∪ B = {1, 2, 3, 4, 5}':op==='Interseção'?'A ∩ B = {3}':'A − B = {1, 2}'}</strong></Result><Note>O elemento 3 pertence aos dois conjuntos e é contado apenas uma vez na união.</Note></div>
}
function Probability(){
 const [blue,setBlue]=useState(3),[red,setRed]=useState(5),n=blue+red
 return <div className="stack"><Range label="Bolas azuis" value={blue} min={1} max={12} onChange={setBlue}/><Range label="Bolas vermelhas" value={red} min={1} max={12} onChange={setRed}/><div className="visual-urn">{Array.from({length:n},(_,i)=><span key={i} className={i<blue?'blue':'red'} aria-label={i<blue?'Azul':'Vermelha'}/>)}</div><Result><strong>Probabilidade de retirar uma azul: {blue}/{n} = {fmt(blue/n*100)}%</strong><p>Após retirar uma azul sem reposição, a probabilidade de outra azul é {blue-1}/{n-1}.</p></Result><Note>Supõe sorteio uniforme. Sem reposição, os eventos podem ser dependentes.</Note></div>
}
function Excel(){
 const [col,setCol]=useState(false),[row,setRow]=useState(false),[dx,setDx]=useState(1),[dy,setDy]=useState(1)
 return <div className="stack"><div className="row wrap"><label><input type="checkbox" checked={col} onChange={e=>setCol(e.target.checked)}/> Fixar coluna ($)</label><label><input type="checkbox" checked={row} onChange={e=>setRow(e.target.checked)}/> Fixar linha ($)</label></div><Range label="Copiar à direita (colunas)" min={0} max={3} value={dx} onChange={setDx}/><Range label="Copiar para baixo (linhas)" min={0} max={3} value={dy} onChange={setDy}/><div className="visual-excel">{Array.from({length:25},(_,i)=>{const x=i%5,y=Math.floor(i/5);return <div key={i} className={x===0&&y===0?'origin':x===dx&&y===dy?'destination':''}>{x===0&&y===0?'Origem':x===dx&&y===dy?'Destino':String.fromCharCode(65+x)+(y+1)}</div>})}</div><Result><strong>={excelRef(1,2,col,row,0,0)} → ={excelRef(1,2,col,row,dx,dy)}</strong></Result><Note>O sinal $ fixa a linha ou a coluna da referência, não a célula que contém a fórmula. Grade esquemática da operação de cópia.</Note></div>
}
function Syntax(){
 const [example,setExample]=useState(0),[i,setI]=useState(-1)
 const examples=[[['O aluno','Sujeito'],['comprou','Verbo transitivo direto'],['um livro','Objeto direto'],['ontem.','Adjunto adverbial de tempo']],[['A professora','Sujeito'],['gosta','Verbo transitivo indireto'],['de música','Objeto indireto'],['à noite.','Adjunto adverbial de tempo']],[['As crianças','Sujeito'],['estão','Verbo de ligação'],['felizes.','Predicativo do sujeito']]]
 const parts=examples[example]
 return <div className="stack"><Choice label="Frase" values={['Exemplo 1','Exemplo 2','Exemplo 3']} value={'Exemplo '+(example+1)} onChange={v=>{setExample(Number(v.slice(-1))-1);setI(-1)}}/><p>Toque em cada trecho para identificar a função sintática.</p><div className="visual-sentence">{parts.map(([s,role],n)=><button key={s} className={'visual-word word-'+n+(i===n?' active':'')} onClick={()=>setI(n)} aria-pressed={i===n}>{s}</button>)}</div><Result>{i<0?'Selecione um trecho.':<><strong>{parts[i][0]}</strong><p>{parts[i][1]}</p></>}</Result><Note>Classe de palavra e função sintática não são a mesma coisa. Observe a relação do termo com a oração.</Note></div>
}
function Crase(){
 const [i,setI]=useState(0),[show,setShow]=useState(false)
 const cases=[['Chegamos','a','a escola','à escola','Preposição a + artigo feminino a.'],['Começamos','a','estudar','a estudar','Verbo no infinitivo não recebe artigo feminino.'],['Entreguei','a','ele','a ele','Pronome pessoal não recebe artigo feminino.'],['Referiu-se','a','aquela regra','àquela regra','Preposição a + demonstrativo aquela.']]
 const c=cases[i]
 return <div className="stack"><Choice label="Exemplo" values={['1','2','3','4']} value={String(i+1)} onChange={v=>{setI(Number(v)-1);setShow(false)}}/><div className="visual-sentence"><span className="visual-word word-0">{c[0]}</span><span className="visual-word word-1">{c[1]}</span><span className="visual-word word-2">{c[2]}</span></div><button className="btn" onClick={()=>setShow(!show)}>{show?'Ocultar análise':'Ver se ocorre crase'}</button>{show&&<Result><strong>{c[0]} {c[3]}.</strong><p>{c[4]}</p></Result>}<Note>Verifique a exigência da preposição e a presença de artigo ou demonstrativo compatível.</Note></div>
}
function Energy(){
 const [watts,setWatts]=useState(100),[hours,setHours]=useState(5),[days,setDays]=useState(30),kwh=watts/1000*hours*days
 return <div className="stack"><Range label="Potência (W)" value={watts} min={10} max={2000} step={10} onChange={setWatts}/><Range label="Horas de uso por dia" value={hours} min={1} max={24} onChange={setHours}/><Range label="Dias" value={days} min={1} max={30} onChange={setDays}/><div className="visual-bars"><div><span>Consumo</span><div><i style={{width:kwh/(2*24*30)*100+'%'}}/></div><strong>{fmt(kwh)} kWh</strong></div></div><Result><strong>{fmt(watts/1000)} kW × {hours} h × {days} dias = {fmt(kwh)} kWh</strong></Result><Note>Estimativa com potência constante durante todo o uso. Watt mede potência, kWh mede energia.</Note></div>
}
function Graph(){
 const [a,setA]=useState(1),[b,setB]=useState(0),[x,setX]=useState(2),y=a*x+b
 const px=(n:number)=>170+n*20,py=(n:number)=>110-n*10
 return <div className="stack"><Range label="Coeficiente angular a" min={-2} max={2} value={a} onChange={setA}/><Range label="Intercepto b" min={-3} max={3} value={b} onChange={setB}/><Range label="Valor x" min={-3} max={3} value={x} onChange={setX}/><Stage label={'Gráfico de y = '+a+'x + '+b}>{Array.from({length:9},(_,i)=><path key={i} d={'M'+px(i-4)+' 20V200 M90 '+py(i-4)+'H250'} className="v-dashed" opacity=".4"/>)}<path d="M65 110H275 M170 15V205" className="v-line"/><path d={'M'+px(-3)+' '+py(-3*a+b)+' L'+px(3)+' '+py(3*a+b)} className="v-blue-line" strokeWidth="3"/><circle cx={px(x)} cy={py(y)} r="6" className="v-green"/><text x="280" y="114">x</text><text x="177" y="18">y</text></Stage><Result><strong>f({x}) = {a} × ({x}) + ({b}) = {y}</strong><p>{a>0?'Crescente':a<0?'Decrescente':'Constante'}. Intercepto em y = {b}.</p></Result><Note>Escala horizontal: 20 px por unidade; vertical: 10 px por unidade. A inclinação algébrica é a.</Note></div>
}
function Mean(){
 const [n,setN]=useState(10),values=[4,6,8,n],mean=values.reduce((a,b)=>a+b,0)/4,max=20
 return <div className="stack"><Range label="Alterar o quarto valor" value={n} min={0} max={20} onChange={setN}/><Stage label={'Quatro valores e média '+fmt(mean)}>{values.map((v,i)=><g key={i}><rect x={40+70*i} y={185-v/max*150} width="38" height={v/max*150} rx="4" className="v-blue"/><text x={59+i*70} y={178-v/max*150} textAnchor="middle">{v}</text><text x={59+i*70} y="203" textAnchor="middle">{i+1}</text></g>)}<path d={'M25 '+(185-mean/max*150)+' H320'} className="v-green-line" strokeWidth="2" strokeDasharray="5 4"/></Stage><Result><strong>({values.join(' + ')}) ÷ 4 = {fmt(mean)}</strong></Result><Note>A linha verde indica a média. Valores extremos deslocam a média, mesmo sem mudar os outros dados.</Note></div>
}

function LinuxMode(){
 const [modes,setModes]=useState([6,4,0])
 const labels=['Proprietário','Grupo','Outros']
 return <div className="stack"><p>Marque permissões básicas para um arquivo Linux. Observe o modo octal.</p>{modes.map((mode,i)=><div className="stack" key={i}><strong>{labels[i]} · {linuxMode(mode)}</strong><div className="visual-choice" role="group" aria-label={labels[i]}>{[4,2,1].map((bit,j)=><button key={bit} className="btn btn-sm" type="button" aria-pressed={Boolean(mode&bit)} onClick={()=>setModes(old=>old.map((v,n)=>n===i?v^bit:v))}>{['r · leitura','w · escrita','x · execução'][j]} ({bit})</button>)}</div></div>)}<Result><strong>chmod {modes.join('')} arquivo</strong><p>{modes.map(linuxMode).join('')}</p></Result><Note>Simulação de bits tradicionais, sem ACL, privilégios especiais nem permissões dos diretórios ancestrais. Não executa comandos.</Note></div>
}
function SqlGroup(){
 const [min,setMin]=useState(0),[count,setCount]=useState(1),r=groupTickets(min,count)
 return <div className="stack"><Range label="WHERE: valor mínimo (0 = sem filtro)" min={0} max={35} step={5} value={min} onChange={setMin}/><Range label="HAVING: mínimo de linhas por grupo" min={1} max={4} value={count} onChange={setCount}/><table className="visual-table"><caption>Chamados antes do GROUP BY</caption><thead><tr><th>Setor</th><th>Valor</th><th>WHERE</th></tr></thead><tbody>{r.rows.map((row,i)=><tr key={i}><td>{row.sector}</td><td>{row.value??'NULL'}</td><td>{r.filtered.includes(row)?'Incluído':'Excluído'}</td></tr>)}</tbody></table><Result><pre style={{whiteSpace:'pre-wrap',overflowWrap:'anywhere'}}>SELECT setor, COUNT(*), COUNT(valor), SUM(valor) FROM chamados {min>0?'WHERE valor >= '+min+' ':''}GROUP BY setor HAVING COUNT(*) &gt;= {count};</pre><table className="visual-table"><thead><tr><th>Setor</th><th>COUNT(*)</th><th>COUNT(valor)</th><th>SUM</th></tr></thead><tbody>{r.groups.map(g=><tr key={g.sector}><td>{g.sector}</td><td>{g.count}</td><td>{g.countValue}</td><td>{g.sum??'NULL'}</td></tr>)}</tbody></table>{!r.groups.length&&<p>Nenhum grupo atende aos filtros.</p>}</Result><Note>WHERE filtra linhas; HAVING filtra grupos. COUNT(valor) ignora NULL. SUM de um grupo sem valores não nulos retorna NULL. Simulação local, sem executar SQL externo.</Note></div>
}
function RecoveryTargets(){
 const [rto,setRto]=useState(90),[rpo,setRpo]=useState(20),[restore,setRestore]=useState(75),[loss,setLoss]=useState(30),r=recoveryTargets(rto,rpo,restore,loss)
 return <div className="stack"><Range label="Meta RTO (min)" min={0} max={180} step={5} value={rto} onChange={setRto}/><Range label="Meta RPO (min)" min={0} max={180} step={5} value={rpo} onChange={setRpo}/><Range label="Tempo até retorno funcional (min)" min={0} max={180} step={5} value={restore} onChange={setRestore}/><Range label="Dados perdidos em tempo (min)" min={0} max={180} step={5} value={loss} onChange={setLoss}/><Stage label={'Perda '+loss+' minutos; recuperação '+restore+' minutos'}><path d="M20 110H320" className="v-line" strokeWidth="2"/><path d={'M'+(170-loss*0.8)+' 110H170'} className="v-blue-line" strokeWidth="7"/><path d={'M170 110H'+(170+restore*0.8)} className="v-green-line" strokeWidth="7"/><circle cx="170" cy="110" r="7" className="v-fill"/><text x="170" y="90" textAnchor="middle">Falha</text><text x="82" y="145" textAnchor="middle">Dados: {loss} min</text><text x="260" y="165" textAnchor="middle">Retorno: {restore} min</text></Stage><Result><p><strong>RTO: {r.rtoMet?'Atendido':'Não atendido'}</strong> · {restore} / {rto} min</p><p><strong>RPO: {r.rpoMet?'Atendido':'Não atendido'}</strong> · {loss} / {rpo} min</p></Result><Note>RTO é objetivo de tempo de recuperação; RPO é objetivo de perda temporal aceitável. Atender um não garante atender o outro.</Note></div>
}

function Quadratic(){
 const [a,setA]=useState(1),[b,setB]=useState(-4),[c,setC]=useState(3),r=quadratic(a,b,c)
 const px=(x:number)=>170+15*x,py=(y:number)=>110-y*4
 const points=Array.from({length:161},(_,i)=>{const x=-8+i/10;return px(x)+','+py(a*x*x+b*x+c)}).join(' ')
 return <div className="stack">
 <Choice label="Coeficiente a (não nulo)" values={['-2','-1','1','2']} value={String(a)} onChange={v=>setA(Number(v))}/>
 <Range label="Coeficiente b" min={-6} max={6} value={b} onChange={setB}/><Range label="Coeficiente c" min={-8} max={8} value={c} onChange={setC}/>
 <Stage label={'Parábola; vértice '+fmt(r.x)+', '+fmt(r.y)}><defs><clipPath id="quad-window"><rect x="50" y="10" width="240" height="200"/></clipPath></defs><path d="M40 110H300 M170 10V210" className="v-line"/><g clipPath="url(#quad-window)"><polyline points={points} fill="none" className="v-blue-line" strokeWidth="2.5"/><circle cx={px(r.x)} cy={py(r.y)} r="5" className="v-green"/>{r.roots.map(x=><circle key={x} cx={px(x)} cy="110" r="4" className="v-blue"/>)}</g><text x="305" y="114">x</text><text x="177" y="16">y</text></Stage>
 <Result><strong>f(x) = ({a})x² + ({b})x + ({c})</strong><p>Δ = {fmt(r.delta)} · {r.roots.length===0?'Sem raízes reais':r.roots.length===1?'Raiz dupla: '+fmt(r.roots[0]):'Raízes: '+r.roots.map(fmt).join(' e ')}</p><p>{a>0?'Mínimo':'Máximo'} no vértice ({fmt(r.x)}, {fmt(r.y)}).</p></Result>
 <Note>Δ determina a quantidade de raízes reais; o sinal de a define a concavidade. Gráfico com escala fixa e recorte; valores fora da janela continuam válidos.</Note></div>
}
function Progressions(){
 const [kind,setKind]=useState<'PA'|'PG'>('PA'),[first,setFirst]=useState(2),[ratio,setRatio]=useState(2),[n,setN]=useState(5),r=progression(first,ratio,n,kind),max=Math.max(1,...r.terms)
 return <div className="stack"><Choice label="Tipo de sequência" values={['PA','PG']} value={kind} onChange={v=>setKind(v as 'PA'|'PG')}/><Range label="Primeiro termo" min={1} max={5} value={first} onChange={setFirst}/><Range label={kind==='PA'?'Diferença r':'Multiplicador q'} min={1} max={4} value={ratio} onChange={setRatio}/><Range label="Quantidade de termos" min={2} max={8} value={n} onChange={setN}/>
 <div className="visual-bars">{r.terms.map((v,i)=><div key={i}><span>a{i+1}</span><div><i style={{width:100*v/max+'%'}}/></div><strong>{fmt(v)}</strong></div>)}</div>
 <Result><strong>{kind==='PA'?first+' + ('+n+' − 1) × '+ratio:first+' × '+ratio+'^('+n+' − 1)'} = {fmt(r.last)}</strong><p>Soma: {fmt(r.sum)}</p></Result><Note>Exemplo com parâmetros positivos. Compare diferença constante na PA e multiplicação constante na PG. Cada gráfico é normalizado pelo maior termo exibido.</Note></div>
}
function RouteMatch(){
 const [host,setHost]=useState(170),r=routeChoices(host)
 return <div className="stack"><Range label="Último octeto do destino 192.168.10.x" min={0} max={255} value={host} onChange={setHost}/><div className="visual-deck">{r.routes.map(route=><div key={route.prefix} className={'visual-node '+(route.prefix===r.selected.prefix?'active':'')}><strong>{route.label}</strong><span>{route.match?'Corresponde':'Não corresponde'} · via {route.via}</span></div>)}</div>
 <Result><strong>192.168.10.{host} → {r.selected.label}</strong><p>Próximo salto {r.selected.via}. O maior prefixo correspondente prevalece entre as rotas instaladas.</p></Result><Note>Exemplo de decisão de encaminhamento, não de atribuição de endereços válidos a hosts. A rota padrão perde para prefixos mais específicos.</Note></div>
}
function ServiceBudget(){
 const [window,setWindow]=useState(2000),[down,setDown]=useState(15),[target,setTarget]=useState(99.5),r=availability(window,down,target)
 return <div className="stack"><Range label="Janela (minutos)" min={1000} max={10000} step={1000} value={window} onChange={setWindow}/><Choice label="Meta de disponibilidade" values={['99','99.5','99.9','99.99']} value={String(target)} onChange={v=>setTarget(Number(v))}/><Range label="Indisponibilidade observada (minutos)" min={0} max={100} value={down} onChange={setDown}/>
 <div className="visual-bars">{[['Limite',r.budget],['Observado',down]].map(([label,v])=><div key={label}><span>{label}</span><div><i style={{width:100*Number(v)/Math.max(1,r.budget,down)+'%'}}/></div><strong>{fmt(Number(v))} min</strong></div>)}</div>
 <Result><strong>{r.met?'Meta atendida':'Meta não atendida'}</strong><p>Disponibilidade observada: {fmt(r.observed)}% · limite de parada: {fmt(r.budget)} min.</p></Result><Note>Modelo com janela integral, sem exclusões contratuais. Disponibilidade observada não comprova todos os critérios de um SLA.</Note></div>
}
function Counting(){
 const [n,setN]=useState(5),[k,setK]=useState(2),r=counting(n,k)
 return <div className="stack"><Range label="Pessoas disponíveis" min={2} max={8} value={n} onChange={v=>{setN(v);setK(old=>Math.min(old,v))}}/><Range label="Pessoas escolhidas" min={1} max={n} value={k} onChange={setK}/>
 <div className="visual-deck">{Array.from({length:n},(_,i)=><div key={i} className={'visual-node '+(i<k?'active':'')}><strong>{String.fromCharCode(65+i)}</strong><span>{i<k?'Exemplo escolhido':'Disponível'}</span></div>)}</div>
 <Result><p><strong>{fmt(r.ordered)} formas</strong> com {k} cargos distintos (ordem importa).</p><p><strong>{fmt(r.unordered)} grupos</strong> sem cargos (ordem não importa).</p><p>Divida os arranjos por {k}! para remover as ordens repetidas.</p></Result><Note>Elementos distintos, sem repetição; desenho mostra uma escolha possível, não enumera todas.</Note></div>
}

const LABS:Record<string,()=>ReactNode>={'quadratic':Quadratic,'progressions':Progressions,'route-match':RouteMatch,'service-budget':ServiceBudget,'counting':Counting,'linux-mode':LinuxMode,'sql-group':SqlGroup,'recovery-targets':RecoveryTargets,tcp:TCP,raid:Raid,subnet:Subnet,join:Join,fraction:Fraction,percent:Percent,equation:Equation,geometry:Geometry,pythagoras:Pythagoras,truth:Truth,venn:Venn,probability:Probability,excel:Excel,syntax:Syntax,crase:Crase,energy:Energy,graph:Graph,mean:Mean}
export default function VisualLab({resource}:{resource:VisualResource}){const Lab=LABS[resource.id];return Lab?<Lab/>:<Deck r={resource}/>}
