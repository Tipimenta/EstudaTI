import test from 'node:test'
import assert from 'node:assert/strict'
import {readFile} from 'node:fs/promises'
import ts from 'typescript'
async function load(path){const source=await readFile(new URL(path,import.meta.url),'utf8');const out=ts.transpileModule(source,{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.ESNext}}).outputText;return import('data:text/javascript;base64,'+Buffer.from(out).toString('base64'))}
const m=await load('../src/visual/model.ts'),c=await load('../src/visual/catalog.ts')
test('catálogo sem duplicação, conteúdo válido e vínculo exato',()=>{assert.equal(c.resources.length,68);assert.equal(new Set(c.resources.map(r=>r.id)).size,68);for(const r of c.resources){assert.ok(r.topics.length&&r.title);if(r.steps)assert.ok(r.steps.length>=3&&r.steps.every(s=>s.length===2&&s.every(Boolean)))}assert.equal(c.matchingVisuals('PM-SP 2027 · Crase')[0].id,'crase');assert.equal(c.matchingVisuals('Protocolos · TCP: handshake, sequência, ACK e retransmissão')[0].id,'tcp');assert.equal(c.matchingVisuals('Assunto não cadastrado').length,0)})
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
