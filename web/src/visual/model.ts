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
