export function raidCapacity(level:0|1|5|6,disks:number,capacity:number){
 const min=level===0?2:level===1?2:level===5?3:4
 if(!Number.isInteger(disks)||disks<min||capacity<=0)throw new Error('Configuração inválida')
 return {raw:disks*capacity,usable:(level===1?1:disks-(level===5?1:level===6?2:0))*capacity,tolerance:level===0?0:level===1?disks-1:level===5?1:2}
}
export function subnet(prefix:number,host:number){
 if(!Number.isInteger(prefix)||prefix<24||prefix>30||!Number.isInteger(host)||host<0||host>255)throw new Error('IPv4 fora do exemplo')
 const size=2**(32-prefix),network=Math.floor(host/size)*size
 return {size,network,broadcast:network+size-1,first:network+1,last:network+size-2,usable:size-2,mask:256-size}
}
export function percentPrice(base:number,change:number,second=0){
 return {first:base*(100+change)/100,final:base*(100+change)*(100+second)/10000}
}
export function truth(p:boolean,q:boolean){return {and:p&&q,or:p||q,imp:!p||q,iff:p===q,contra:!p||q}}
export function linear(a:number,b:number,c:number){if(a===0)throw new Error('a não pode ser zero');return (c-b)/a}
export function excelRef(col:number,row:number,fixCol:boolean,fixRow:boolean,dx:number,dy:number){
 const c=col+(fixCol?0:dx),r=row+(fixRow?0:dy)
 if(c<0||c>25||r<1)throw new Error('Referência fora do exemplo')
 return (fixCol?'$':'')+String.fromCharCode(65+c)+(fixRow?'$':'')+r
}
export function joins(kind:'inner'|'left'){
 const customers=[{id:1,name:'Ana'},{id:2,name:'Bruno'},{id:3,name:'Caio'}]
 const orders=[{cid:1,order:'A10'},{cid:1,order:'A11'},{cid:3,order:'A12'}]
 return customers.flatMap(c=>{const found=orders.filter(o=>o.cid===c.id).map(o=>({name:c.name,order:o.order}));return found.length?found:kind==='left'?[{name:c.name,order:'NULL'}]:[]})
}

export function linuxMode(mode:number){
 if(!Number.isInteger(mode)||mode<0||mode>7)throw new Error('Modo inválido')
 return [4,2,1].map((bit,i)=>mode&bit?'rwx'[i]:'-').join('')
}
export function groupTickets(minValue:number,minCount:number){
 const rows=[{sector:'TI',value:10},{sector:'TI',value:30},{sector:'TI',value:null},{sector:'RH',value:20},{sector:'RH',value:5},{sector:'Compras',value:null}]
 const filtered=rows.filter(r=>minValue===0||(r.value!==null&&r.value>=minValue))
 const groups=[...new Set(filtered.map(r=>r.sector))].map(sector=>{
  const rs=filtered.filter(r=>r.sector===sector),values=rs.flatMap(r=>r.value===null?[]:[r.value])
  return {sector,count:rs.length,countValue:values.length,sum:values.length?values.reduce((a,b)=>a+b,0):null}
 }).filter(r=>r.count>=minCount)
 return {rows,filtered,groups}
}
export function recoveryTargets(rto:number,rpo:number,restore:number,loss:number){
 if([rto,rpo,restore,loss].some(n=>!Number.isFinite(n)||n<0))throw new Error('Tempo inválido')
 return {rtoMet:restore<=rto,rpoMet:loss<=rpo}
}

export function quadratic(a:number,b:number,c:number){
 if(![a,b,c].every(Number.isFinite)||a===0)throw new Error('Coeficientes inválidos')
 const delta=b*b-4*a*c,x=-b/(2*a)
 const roots=delta<0?[]:delta===0?[x]:[(-b-Math.sqrt(delta))/(2*a),(-b+Math.sqrt(delta))/(2*a)].sort((u,v)=>u-v)
 return {delta,x,y:a*x*x+b*x+c,roots}
}
export function progression(first:number,ratio:number,n:number,kind:'PA'|'PG'){
 if(!Number.isInteger(n)||n<1||n>12)throw new Error('Número de termos inválido')
 const terms=Array.from({length:n},(_,i)=>kind==='PA'?first+i*ratio:first*ratio**i)
 return {terms,last:terms[n-1],sum:terms.reduce((a,b)=>a+b,0)}
}
export function availability(window:number,downtime:number,target:number){
 if(![window,downtime,target].every(Number.isFinite)||window<=0||downtime<0||downtime>window||target<0||target>100)throw new Error('Valores inválidos')
 const budget=window*(100-target)/100,observed=100*(window-downtime)/window
 return {budget,observed,met:downtime<=budget+1e-9}
}
export function counting(n:number,k:number){
 if(!Number.isInteger(n)||!Number.isInteger(k)||n<1||n>12||k<1||k>n)throw new Error('Valores inválidos')
 let ordered=1,factorial=1
 for(let i=0;i<k;i++){ordered*=n-i;factorial*=i+1}
 return {ordered,unordered:ordered/factorial}
}
// Exemplo de rotas instaladas em uma rede IPv4, todas com os mesmos 24 bits iniciais.
export function routeChoices(host:number){
 if(!Number.isInteger(host)||host<0||host>255)throw new Error('Octeto inválido')
 const routes=[{prefix:0,label:'0.0.0.0/0',via:'A',match:true},{prefix:24,label:'192.168.10.0/24',via:'B',match:true},{prefix:25,label:'192.168.10.128/25',via:'C',match:host>=128},{prefix:27,label:'192.168.10.160/27',via:'D',match:host>=160&&host<192}]
 const selected=routes.filter(r=>r.match).sort((a,b)=>b.prefix-a.prefix)[0]
 return {routes,selected}
}
