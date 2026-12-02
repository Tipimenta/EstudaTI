import test from 'node:test'
import assert from 'node:assert/strict'
import {readFile} from 'node:fs/promises'
import ts from 'typescript'
async function load(path){const source=await readFile(new URL(path,import.meta.url),'utf8');const out=ts.transpileModule(source,{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.ESNext}}).outputText;return import('data:text/javascript;base64,'+Buffer.from(out).toString('base64'))}
const m=await load('../src/visual/model.ts'),c=await load('../src/visual/catalog.ts')
test('catálogo sem duplicação, conteúdo válido e vínculo exato',()=>{assert.equal(c.resources.length,45);assert.equal(new Set(c.resources.map(r=>r.id)).size,45);for(const r of c.resources){assert.ok(r.topics.length&&r.title);if(r.steps)assert.ok(r.steps.length>=3&&r.steps.every(s=>s.length===2&&s.every(Boolean)))}assert.equal(c.matchingVisuals('PM-SP 2027 · Crase')[0].id,'crase');assert.equal(c.matchingVisuals('Protocolos · TCP: handshake, sequência, ACK e retransmissão')[0].id,'tcp');assert.equal(c.matchingVisuals('Assunto não cadastrado').length,0)})
test('RAID capacidade, tolerância e mínimos',()=>{assert.deepEqual(m.raidCapacity(5,4,2),{raw:8,usable:6,tolerance:1});assert.equal(m.raidCapacity(6,4,2).usable,4);assert.equal(m.raidCapacity(1,4,2).tolerance,3);assert.throws(()=>m.raidCapacity(6,3,2))})
test('IPv4: limites de rede e broadcast',()=>{assert.deepEqual(m.subnet(26,70),{size:64,network:64,broadcast:127,first:65,last:126,usable:62,mask:192});assert.equal(m.subnet(30,255).network,252);assert.equal(m.subnet(24,0).usable,254)})
test('percentuais sucessivos e equações',()=>{assert.equal(m.percentPrice(100,10,-10).final,99);assert.equal(m.linear(3,5,17),4)})
test('implicação e contrapositiva',()=>{for(const p of [true,false])for(const q of [true,false])assert.equal(m.truth(p,q).imp,m.truth(p,q).contra);assert.equal(m.truth(true,false).imp,false)})
test('referências Excel e JOIN',()=>{assert.equal(m.excelRef(1,2,true,false,1,1),'$B3');assert.equal(m.excelRef(1,2,false,true,1,1),'C$2');assert.equal(m.joins('inner').length,3);assert.equal(m.joins('left').length,4);assert.ok(m.joins('left').some(r=>r.name==='Bruno'&&r.order==='NULL'))})

test('24 desafios visuais com vínculo e alternativas válidas',async()=>{const v=await load('../src/visual/challenges.ts');assert.equal(v.challenges.length,24);assert.equal(new Set(v.challenges.map(x=>x.id)).size,24);for(const x of v.challenges){assert.ok(c.resources.some(r=>r.id===x.id));assert.equal(new Set(x.options).size,4);assert.ok(Number.isInteger(x.correct)&&x.correct>=0&&x.correct<4);assert.ok(x.explanation.length>10)}})
