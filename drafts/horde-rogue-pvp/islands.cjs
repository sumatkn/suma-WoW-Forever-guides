// Levels 30–39, Content. Test the built script against a small document.
// Passing these checks does not test a browser, real storage or live gameplay.
'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs')
const path=require('node:path')
const run=require('./route-logic.cjs')
const source=fs.readFileSync(path.join(__dirname,'../../dist/horde-rogue-pvp.html'),'utf8')
const test=(fn,settings={})=>run(fn,source,require('./talent-rules.json'),{level:30,...settings})
const read=()=>Object.fromEntries(['firstAction','route','plan','train','fight','purchases','next','kit'].map(id=>[id,$(id).innerHTML]))
const fresh=test(read)
assert.match(fresh.firstAction,/Kidney Shot.*Disarm Trap.*Darkspear Islands.*Camp/)
assert.match(fresh.route,/Camp.*2,000.*Valley of Honor.*Undercity.*Merchant Coast/s)
assert.match(fresh.plan,/Hold Camp or Ruins.*Later.*Blind.*Later.*Insurgent’s Band.*21 points.*Hemorrhage.*Preparation at 31/s)
assert.match(fresh.train,/Shenthul.*Flash Powder.*Crippling Poison.*still need Poisons.*stuns.*Hinott/s)
assert.match(fresh.fight,/Camp.*southwest.*Ruins.*southeast.*banner.*teammate.*map shows.*Horde owns.*Two coming.*Bring flag.*hold none.*regroup/s)
assert.match(fresh.fight,/only defender.*stay by the banner.*scouts toward the middle/s)
assert.match(fresh.purchases,/Friendly.*Honored.*Revered.*Creeg Bothunk.*no XP lock.*three Darkspear Islands Marks.*150 or 100.*1,200 XP.*1,500 XP.*games first.*At 40.*Arathi Basin/s)
assert.match(fresh.next,/Darkspear Islands.*Honored.*9,000.*Insurgent’s Band/s)
assert.doesNotMatch(fresh.next,/About \d+ matches/)
for(const race of ['Orc','Troll','Undead','Windshaper']){
 const entry=test(read,{race,level:34})
 assert.match(entry.train,race==='Undead'?/Carolyn Ward/:/Shenthul/)
 assert.match(entry.train,/Fadeleaf.*Blinding Powder for Blind.*Wound Poison.*Deathweed.*17s 50c/s)
 assert.match(entry.fight,/Two pursuers.*10 yards.*bleed breaks Blind.*Without powder.*Gouge/s)
 assert.match(entry.fight,new RegExp('Playing as '+race))
}
const gear=test(read,{level:38})
assert.match(gear.purchases,/Insurgent’s Band.*11 Stamina.*12 Attack Power.*Legionnaire’s Band.*8 Agility.*6 more Stamina.*both.*57–107.*2.80.*off hand.*main-hand dagger/s)
assert.doesNotMatch(gear.route,/Start with one game at 30/)
const old=test(read,{level:39,c30:true,c31:true,c32:true})
assert.doesNotMatch(old.plan,/ checked /)
const saved=test(read,{level:39,islandsHoldSouth:true,islandsBlindSecond:false,islandsRingDecision:true})
for(const [key,task,done] of [['islandsHoldSouth','Hold Camp or Ruins',true],['islandsBlindSecond','second pursuer',false],['islandsRingDecision','stay for Insurgent’s Band',true]]){
 const label=saved.plan.split('<label').find(x=>x.includes('data-key="'+key+'"')).split('</label>')[0]
 assert.ok(label.includes(task))
 assert.equal(label.includes(' checked '),done)
}
const count=test(()=>{
 let n=0
 for(let b=0;b<=2;b++)for(let r=0;r<=5;r++)for(let l=30;l<=39;l++){
  $('build').value=String(b)
  $('legacy').value=String(r)
  choose(l)
  const ok=(v,what)=>{if(!v)throw Error('Level '+l+', build '+b+', Talented '+r+' — '+what)}
  const fight=$('fight').textContent,train=$('train').textContent
  const shift=(b===1?2:0)-r
  for(const [name,available] of [['Hemorrhage',l>=30+shift],['Preparation',l>=31+shift],['Blind',l>=34],
   ['Boot Knife',b!==2&&l>=35+shift],['Boot Knife 5/5',b!==2&&l>=39+shift],
   ['Death Mark',b!==2&&l>=40+shift],['Improved Sprint 2/2',b===2&&l>=42-r]]){
   ok(fight.includes(name)===available,name)
  }
  ok(/Premeditation.*Cheap Shot.*Initiative 3\/3.*fifth.*25 Energy.*Kidney Shot.*Eviscerate.*instead/s.test(fight),'finisher choice')
  ok(['Shank','Vanish','Disarm Trap',l>=30+shift?'Hemorrhage':'Sinister Strike'].every(s=>fight.includes(s)),'combat actions')
  ok(train.includes('Flash Powder')&&train.includes('Blinding Powder for Blind')===(l>=34),'reagents')
  ok(train.includes('apply Wound Poison')===(l>=32),'coating')
  ok(($('plan').innerHTML.match(/<label /g)||[]).length===1+Number(l>=34)+Number(l>=38),'active tasks')
  ok(($('kit').innerHTML.match(/<div class=row>/g)||[]).length===18,'slots')
  ok($('route').textContent.includes('Darkspear Islands')&&$('next').textContent.includes('Darkspear Islands'),'default destination')
  ok(!/undefined|NaN|\[object Object\]/.test(['firstAction','plan','route','fight','train','next','purchases','kit'].map(id=>$(id).textContent).join(' ')),'empty field')
  n++
 }
 return n
})
assert.equal(count,180)
const plans=test(()=>{
 const change=(id,v)=>{$(id).value=String(v);$(id).onchange()}
 const result=()=>$('next').textContent
 change('s2',1);change('p2',5000);change('r2',100);change('xp',600);change('avg',150)
 const short=result()
 change('xp',1500);const tied=result()
 change('xp',1800);const enough=result()
 change('xp','');change('avg','')
 change('s2',2);const mace=result()
 change('s2',3);const met=result()
 change('s2',0);change('goal',2);change('targetRep',1);const seal=result()
 return {short,tied,enough,mace,met,seal}
},{level:39})
assert.match(plans.short,/1,000.*10 matches.*4 matches.*reach 40.*keep your standing/s)
assert.match(plans.tied,/reach 40/)
assert.match(plans.enough,/2 matches left.*Insurgent’s Band/s)
assert.doesNotMatch(plans.enough,/reach 40/)
assert.match(plans.mace,/Revered.*Bludgeon.*trained maces/s)
assert.match(plans.met,/Target met/)
assert.match(plans.seal,/Friendly.*Relentless Raider’s Seal/s)
assert.doesNotMatch(plans.seal,/Insurgent’s Band/)
console.log(count+' combinations passed for levels 30–39. Checked default entry, four races, old and new tasks, gear choices, standings and XP boundaries.')
