// Pass 2, levels 20–29. Exercise the compiled text and conditions in the
// lightweight document. Layout, actual storage and in-game behavior need separate checks.
'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs')
const path=require('node:path')
const run=require('./route-logic.cjs')
const source=fs.readFileSync(path.join(__dirname,'../../dist/horde-rogue-pvp.html'),'utf8')
const test=(fn,saved={})=>run(fn,source,require('./talent-rules.json'),{level:20,...saved})
const read=()=>Object.fromEntries(['firstAction','route','plan','train','fight','purchases','next','kit'].map(id=>[id,$(id).innerHTML]))
const fresh=test(read)
assert.match(fresh.route,/Farm.*Poisons.*Shenthul/s)
assert.match(fresh.train,/Shenthul.*Tide Razor.*twice.*Fizzule.*Whistle.*Pick Pocket.*Silixiz.*Gallywix.*without poison.*Whistle.*Cache.*Touch of Zanzil.*Hinott.*second quest.*Crippling Poison/s)
assert.match(fresh.train,/3s 50c/)
assert.match(fresh.plan,/Later.*At 26, train Cheap Shot/s)
assert.doesNotMatch(fresh.fight,/Cheap Shot/)
assert.match(fresh.firstAction,/Poisons.*Arathi Basin/)
assert.match(fresh.fight,/Gray.*10 seconds.*Half red.*60 seconds.*solid red.*Half blue.*solid blue/i)
assert.match(fresh.purchases,/Friendly.*Honored.*Revered/s)
assert.match(fresh.purchases,/no XP lock/)
assert.match(fresh.purchases,/1,200 XP to reach 30.*2,000 XP.*last game/s)
assert.match(fresh.next,/Arathi Basin.*Friendly.*3,000.*Talisman/s)
assert.doesNotMatch(fresh.kit,/control break/i)
const saved=test(read,{level:28,c20:true,c21:false,c22:true})
for(const [k,task,done] of [['c20','Poisons quest chain',true],['c21','Cheap Shot',false],['c22','belt or boots',true]]){
 const label=saved.plan.split('<label').find(x=>x.includes('data-key="'+k+'"')).split('</label>')[0]
 assert.ok(label.includes(task))
 assert.equal(label.includes(' checked '),done)
}
const count=test(()=>{
 let n=0
 for(let b=0;b<=2;b++)for(let r=0;r<=5;r++)for(let l=20;l<=29;l++){
  $('build').value=String(b)
  $('legacy').value=String(r)
  choose(l)
  const msg='level '+l+', build '+b+', Talented '+r
  const ok=(v,what)=>{if(!v)throw Error(msg+' — '+what)}
  const fight=$('fight').textContent,train=$('train').textContent
  const delay=b===1?2:0
  for(const [name,level] of [['Premeditation',20+delay-r],['Ghostly Strike',25+delay-r],
   ['Vanish',22],['Shank',24],['Detect Traps',24],['Cheap Shot',26],['Hemorrhage',30+delay-r],['Preparation',31+delay-r]]){
    ok(fight.includes(name)===(l>=level),name)
  }
  ok(fight.includes('Initiative 3/3')===(l>=Math.max(26,27+delay-r)),'five-point opener')
  ok(!/Kidney Shot|Death Mark|Blind/.test(fight),'future moves')
  ok(train.includes('Flash Powder')===(l>=22),'powder')
  ok(fight.includes('Crippling Poison')&&fight.includes('flag'),'coating at Farm')
  ok(!/undefined|NaN|\[object Object\]/.test(['plan','route','fight','train','next','purchases','kit'].map(id=>$(id).textContent).join(' ')),'missing content')
  ok($('route').textContent.includes('Arathi Basin')&&$('next').textContent.includes('Arathi Basin'),'default map')
  ok(($('plan').innerHTML.match(/<label /g)||[]).length===1+Number(l>=26)+Number(l>=28),'tasks')
  n++
 }
 return n
})
assert.equal(count,180)
for(const race of ['Orc','Troll','Undead','Windshaper']){
 const direct=test(read,{race,level:25})
 assert.match(direct.train,/details[^>]*id=poisonChain.*Shenthul.*Whistle.*Hinott/s)
 assert.match(direct.fight,/Ghostly Strike.*7 seconds.*Ambush.*Garrote/s)
 assert.doesNotMatch(direct.fight,/Cheap Shot/)
}
const choices=test(()=>{
 const change=(id,v)=>{$(id).value=String(v);$(id).onchange()}
 const output=()=>$('next').textContent
 change('p1',2000);change('r1',100);change('xp',600);change('avg',150)
 const short=output()
 change('xp','');change('avg','')
 change('s1',1);const belt=output()
 change('s1',2);const boots=output()
 change('s1',3);const done=output()
 return {short,belt,boots,done}
},{level:29})
assert.match(choices.short,/1,000.*10 matches.*4 matches.*reach 30/s)
assert.match(choices.belt,/Honored.*Chain Girdle/s)
assert.match(choices.boots,/Revered.*boots/s)
assert.match(choices.done,/Target met/)
console.log(count+' level, build and Talented combinations passed. Also checked initial text, direct entry for four races, existing task meanings, standings and XP.')
