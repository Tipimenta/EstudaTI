import test from 'node:test'
import assert from 'node:assert/strict'
import {readFile} from 'node:fs/promises'
import ts from 'typescript'
async function load(path){const source=await readFile(new URL(path,import.meta.url),'utf8');const out=ts.transpileModule(source,{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.ESNext}}).outputText;return import('data:text/javascript;base64,'+Buffer.from(out).toString('base64'))}
const m=await load('../src/visual/model.ts'),c=await load('../src/visual/catalog.ts')
test('catálogo sem duplicação, conteúdo válido e vínculo exato',()=>{assert.equal(c.resources.length,81);assert.equal(new Set(c.resources.map(r=>r.id)).size,81);for(const r of c.resources){assert.ok(r.topics.length&&r.title);if(r.steps)assert.ok(r.steps.length>=3&&r.steps.every(s=>s.length===2&&s.every(Boolean)))}assert.equal(c.matchingVisuals('PM-SP 2027 · Crase')[0].id,'crase');assert.equal(c.matchingVisuals('Protocolos · TCP: handshake, sequência, ACK e retransmissão')[0].id,'tcp');assert.equal(c.matchingVisuals('Assunto não cadastrado').length,0)})
test('RAID capacidade, tolerância e mínimos',()=>{assert.deepEqual(m.raidCapacity(5,4,2),{raw:8,usable:6,tolerance:1});assert.equal(m.raidCapacity(6,4,2).usable,4);assert.equal(m.raidCapacity(1,4,2).tolerance,3);assert.throws(()=>m.raidCapacity(6,3,2))})
test('IPv4: limites de rede e broadcast',()=>{assert.deepEqual(m.subnet(26,70),{size:64,network:64,broadcast:127,first:65,last:126,usable:62,mask:192});assert.equal(m.subnet(30,255).network,252);assert.equal(m.subnet(24,0).usable,254)})
test('percentuais sucessivos e equações',()=>{assert.equal(m.percentPrice(100,10,-10).final,99);assert.equal(m.linear(3,5,17),4)})
test('implicação e contrapositiva',()=>{for(const p of [true,false])for(const q of [true,false])assert.equal(m.truth(p,q).imp,m.truth(p,q).contra);assert.equal(m.truth(true,false).imp,false)})
test('referências Excel e JOIN',()=>{assert.equal(m.excelRef(1,2,true,false,1,1),'$B3');assert.equal(m.excelRef(1,2,false,true,1,1),'C$2');assert.equal(m.joins('inner').length,3);assert.equal(m.joins('left').length,4);assert.ok(m.joins('left').some(r=>r.name==='Bruno'&&r.order==='NULL'))})

test('44 desafios visuais com vínculo e alternativas válidas',async()=>{const v=await load('../src/visual/challenges.ts');assert.equal(v.challenges.length,44);assert.equal(new Set(v.challenges.map(x=>x.id)).size,44);for(const x of v.challenges){assert.ok(c.resources.some(r=>r.id===x.id));assert.equal(new Set(x.options).size,4);assert.ok(Number.isInteger(x.correct)&&x.correct>=0&&x.correct<4);assert.ok(x.explanation.length>10)}})

test('permissões Linux e recuperação',()=>{assert.equal(m.linuxMode(6),'rw-');assert.equal(m.linuxMode(7),'rwx');assert.equal(m.linuxMode(0),'---');assert.throws(()=>m.linuxMode(8));assert.deepEqual(m.recoveryTargets(90,20,75,30),{rtoMet:true,rpoMet:false});assert.deepEqual(m.recoveryTargets(90,20,90,20),{rtoMet:true,rpoMet:true})})
test('agrupamento SQL com filtros e NULL',()=>{const a=m.groupTickets(0,1);assert.deepEqual(a.groups.find(x=>x.sector==='TI'),{sector:'TI',count:3,countValue:2,sum:40});assert.equal(a.groups.find(x=>x.sector==='Compras').sum,null);assert.equal(m.groupTickets(10,2).groups.length,1);assert.equal(m.groupTickets(35,1).groups.length,0)})
test('novos laboratórios vinculados às aulas',()=>{assert.ok(c.matchingVisuals('Arquivos · Sistemas de arquivos, permissões e ACL').some(r=>r.id==='linux-mode'));assert.ok(c.matchingVisuals('SQL · GROUP BY, HAVING e agregações').some(r=>r.id==='sql-group'));assert.ok(c.matchingVisuals('Continuidade · BIA, RTO, RPO e teste de recuperação').some(r=>r.id==='recovery-targets'))})


test('leitura em seções preserva o texto e não divide código',async()=>{
 const {splitLesson}=await load('../src/components/lessonSections.ts')
 const body='Introdução\n\n## Conceito\ntexto\n\n```python\n# comentário\n## não é título\n```\n\n## Exemplo resolvido\nvalor | unidade\n--- | ---\n1 | m\n\n## Pegadinhas\nAtenção\n'
 const sections=splitLesson(body)
 assert.equal(sections.length,4)
 assert.equal(sections.map(x=>x.markdown).join('\n'),body)
 assert.deepEqual(sections.map(x=>x.kind),['base','base','example','trap'])
 assert.ok(sections[1].markdown.includes('## não é título'))
 assert.equal(splitLesson('').length,0)
 assert.equal(splitLesson('sem título')[0].markdown,'sem título')
})


test('modo por etapas divide subtítulos e conserva teoria integral e código',async()=>{
 const {splitLesson}=await load('../src/components/lessonSections.ts')
 const body='## Fundamentos\n\nTexto\n\n### Um detalhe\n\n```js\n### dentro do código\n```\n\n### Outro detalhe\nTexto final'
 const sections=splitLesson(body,true)
 assert.equal(sections.length,3)
 assert.equal(sections.map(x=>x.markdown).join('\n'),body)
 assert.equal(splitLesson(body).length,1)
 assert.ok(sections[1].markdown.includes('### dentro do código'))
})

test('parábolas: duas raízes, raiz dupla, ausência de raízes e vértice',()=>{
 assert.deepEqual(m.quadratic(1,-4,3),{delta:4,x:2,y:-1,roots:[1,3]})
 assert.deepEqual(m.quadratic(1,-2,1).roots,[1]);assert.deepEqual(m.quadratic(1,0,1).roots,[])
 assert.equal(m.quadratic(-1,4,1).y,5);assert.throws(()=>m.quadratic(0,1,2))
})
test('PA, PG e contagem sem repetição',()=>{
 assert.deepEqual(m.progression(2,3,4,'PA'),{terms:[2,5,8,11],last:11,sum:26})
 assert.deepEqual(m.progression(2,3,4,'PG'),{terms:[2,6,18,54],last:54,sum:80})
 assert.deepEqual(m.counting(6,3),{ordered:120,unordered:20});assert.throws(()=>m.counting(2,3))
})
test('disponibilidade e prefixo mais específico',()=>{
 assert.deepEqual(m.availability(2000,15,99.5),{budget:10,observed:99.25,met:false})
 assert.equal(m.availability(2000,10,99.5).met,true)
 for(const [octet,expected] of [[0,24],[127,24],[128,25],[159,25],[160,27],[191,27],[192,25],[255,25]])assert.equal(m.routeChoices(octet).selected.prefix,expected)
 assert.throws(()=>m.routeChoices(256))
})
test('treze novos recursos e vínculos com aulas',()=>{
 const expected=[['quadratic','ACCESS 2027: Matemática · Função do 2º grau'],['progressions','ACCESS 2027: Matemática · Progressões aritmética e geométrica'],['route-match','Roteamento · Rota mais específica, rotas estáticas e OSPF'],['service-budget','Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua'],['counting','ACCESS 2027: Matemática · Análise combinatória'],['ipv6-address','IPv6 e SLAAC'],['gpo-scope','Windows · GPO, unidades organizacionais e aplicação de políticas'],['pit-recovery','Operação · Backup lógico, WAL, PITR e replicação'],['data-access','Proteção de dados · LGPD: bases legais e dados sensíveis'],['procurement-flow','Contratações públicas · ETP, termo de referência e fiscalização'],['queue-ack','Arquitetura · Monólitos, microsserviços e comunicação assíncrona'],['uml-select','Modelagem · UML: classes, sequência, casos de uso e atividades'],['binary-search-steps','Algoritmos · Complexidade Big-O: constante, linear e quadrática']]
 for(const [id,title] of expected)assert.ok(c.matchingVisuals(title).some(r=>r.id===id),id)
})


test('módulos pedagógicos cobrem as 108 aulas sem duplicar nem alterar IDs',async()=>{
 const {courseCurriculum,courseModules,courseTopicTitle}=await load('../src/components/courseCurriculum.ts')
 const expected={'Língua Portuguesa':39,'Raciocínio Lógico':50,'Conhecimentos Gerais':19}
 for(const [subject,count] of Object.entries(expected)){
   const plan=courseCurriculum[subject]
   const titles=plan.flatMap(m=>m.titles)
   assert.equal(titles.length,count)
   assert.equal(new Set(titles).size,count)
   const rows=titles.map((name,id)=>({id,name,read:id%2===0})).reverse()
   const modules=courseModules(subject,rows)
   const result=modules.flatMap(m=>m.topics)
   assert.deepEqual(result.map(t=>t.name),titles)
   assert.deepEqual(result.map(t=>t.id),titles.map((_,id)=>id))
   assert.ok(result.every(t=>rows.includes(t)))
   assert.ok(modules.every(m=>!m.name.includes('ACCESS')))
   const filtered=rows.filter(t=>t.read)
   assert.deepEqual(courseModules(subject,filtered).flatMap(m=>m.topics).map(t=>t.id),result.filter(t=>t.read).map(t=>t.id))
 }
 assert.equal(courseTopicTitle('ACCESS 2027: Matemática · Equações do 1º grau'),'Equações do 1º grau')
 const extras=[{id:1000,name:'ACCESS 2027: Matemática · Novo assunto'},{id:1001,name:'Outro assunto'}]
 assert.deepEqual(courseModules('Raciocínio Lógico',extras).flatMap(m=>m.topics),extras)
 assert.equal(courseModules('Raciocínio Lógico',extras)[0].name,'Conteúdos complementares do edital')
 assert.equal(courseModules('Redes de Computadores',[{name:'Protocolos · TCP'}])[0].name,'Protocolos')
})
