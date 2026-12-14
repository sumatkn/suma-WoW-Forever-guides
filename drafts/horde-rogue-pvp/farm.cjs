// Levels 40–49 only. Exercise the built lesson with a minimal document.
// These checks do not run a browser or verify live game behavior.
'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs')
const path=require('node:path')
const run=require('./route-logic.cjs')
const source=fs.readFileSync(path.join(__dirname,'../../dist/horde-rogue-pvp.html'),'utf8')
const test=(fn,settings={})=>run(fn,source,require('./talent-rules.json'),{level:40,...settings})
const read=()=>Object.fromEntries(['firstAction','route','plan','train','fight','purchases','next','rankLimits'].map(id=>[id,$(id).innerHTML]))
const start=test(read)
assert.match(start.firstAction,/Stealth Rank 3.*Rank Points.*Arathi Basin.*Farm/s)
assert.match(start.route,/Farm.*Deze Snowbane.*Sir Malory Wheeler.*Hammerfall.*weekly cap.*one match.*Reputation panel.*Players report.*Rank 5/s)
assert.match(start.rankLimits,/Players report a Rank 5 limit/)
assert.match(start.plan,/second attack.*Later.*Shank.*Later.*At 48.*31 points.*Death Mark/s)
assert.match(start.train,/Shenthul.*Wound Poison II.*22s 50c.*Hinott/s)
assert.match(start.fight,/gray.*10 seconds.*60 seconds.*Solid red.*two from Blacksmith.*switch targets.*half blue.*10-second.*60 seconds.*solid blue.*regroup/s)
assert.match(start.fight,/Evasion.*Vanish.*One player watches the flag.*Kidney Shot.*Eviscerate.*Blind.*Without powder.*Gouge/s)
assert.match(start.purchases,/Greater Insignia.*Rutherford Twing.*Talisman.*Leather Girdle.*Leather Boots.*Darkspear Islands.*Exalted.*Creeg Bothunk/s)
assert.match(start.next,/Arathi Basin.*Honored.*9,000.*Leather Girdle/s)
assert.doesNotMatch(start.next,/About [0-9]+ matches/)
const late=test(read,{level:49})
assert.match(late.purchases,/300 reputation.*three games.*From Level 50.*Raider Gloves.*no XP lock.*three marks.*Conquering Arathi Basin.*Conflict at Darkspear Islands.*150 or 100.*2,000 XP.*6,100 XP.*Kidney Shot Rank 2/s)
const group=test(read,{level:46})
assert.match(group.purchases,/Revantusk Village.*79.0, 79.0.*Jintha’Alor.*20 of each.*Primal Torntusk.*78.2, 81.3.*Berserker.*Shadow Hunter.*Blood Drinker.*Soul Eater/s)
for(const race of ['Orc','Troll','Undead','Windshaper']){
 const direct=test(read,{race,level:44})
 assert.match(direct.train,race==='Undead'?/Carolyn Ward/:/Shenthul/)
 assert.match(direct.firstAction,/Shank Rank 2/)
 assert.match(direct.fight,/70 leaves 90.*Rank 1 would leave 80/s)
 assert.match(direct.fight,new RegExp('Playing as '+race))
}
const legacy=test(read,{level:48,c40:true,c41:true,c42:true})
const revised=test(read,{level:48,farmSecondAttack:true,c41:false,farmGearDecision:true})
for(const [key,task] of [['farmSecondAttack','Farm red'],['c41','Shank Rank 2'],['farmGearDecision','choose a reward']]){
 for(const [result,done] of [[legacy,key==='c41'],[revised,key!=='c41']]){
  const label=result.plan.split('<label').find(x=>x.includes('data-key="'+key+'"')).split('</label>')[0]
  assert.ok(label.includes(task))
  assert.equal(label.includes(' checked '),done)
 }
}
const count=test(()=>{
 const scorePairs=[['21.10','26.90'],['19.90','26.10'],['20.70','26.30']]
 let n=0
 for(let b=0;b<=2;b++)for(let r=0;r<=5;r++)for(let l=40;l<=49;l++){
  $('build').value=String(b)
  $('legacy').value=String(r)
  choose(l)
  const ok=(v,what)=>{if(!v)throw Error('Level '+l+', build '+b+', Talented '+r+' — '+what)}
  const fight=$('fight').textContent,train=$('train').textContent
  const shift=(b===1?2:0)-r
  const mark=b!==2&&l>=40+shift
  for(const [name,available] of [['Death Mark',mark],['Boot Knife',b!==2],['Boot Knife 5/5',b!==2&&l>=39+shift],
   ['Improved Sprint 2/2',b===2&&l>=42-r],['Rank 2 costs',l>=44]]){
   ok(fight.includes(name)===available,name)
  }
  ok(train.includes('Death Mark Rank 2')===(mark&&l>=48),'Death Mark training')
  ok(train.includes('Wound Poison III')===(l>=48),'Wound Poison III')
  ok(train.includes(l>=48?'Essence of Agony, two Deathweed and one Crystal Vial':'Essence of Pain, two Deathweed and one Leaded Vial'),'poison materials')
  ok(train.includes('Flash Powder')&&train.includes('Blinding Powder for Blind'),'reagents')
  ok(fight.includes(l>=44?'70 leaves 90':'70 leaves 80'),'Shank energy')
  ok(['Preparation','Cheap Shot','Shank','Kidney Shot','Blind','Vanish','Hemorrhage'].every(s=>fight.includes(s)),'combat')
  ok(($('plan').innerHTML.match(/<label /g)||[]).length===1+Number(l>=44)+Number(l>=48),'active tasks')
  ok(($('kit').innerHTML.match(/<div class=row>/g)||[]).length===18,'17 slots')
  ok(scorePairs[b].every(v=>$('purchases').textContent.includes(v)),'belt scores')
  ok($('route').textContent.includes('Arathi Basin')&&$('next').textContent.includes('Arathi Basin'),'default map')
  ok(!/undefined|NaN|\[object Object\]/.test(['firstAction','plan','route','fight','train','next','purchases','kit'].map(id=>$(id).textContent).join(' ')),'missing value')
  n++
 }
 return n
})
assert.equal(count,180)
const plans=test(()=>{
 const change=(id,v)=>{$(id).value=String(v);$(id).onchange()}
 const result=()=>$('next').textContent
 change('s1',1);change('p1',5000);change('r1',100);change('xp',600);change('avg',150)
 const short=result()
 change('xp',1500);const tied=result()
 change('xp',1800);const enough=result()
 change('s1',2);change('r1','');const boots=result()
 change('s1',3);const done=result()
 change('goal','rank');const rank=result()
 change('goal',1);change('s1',0);change('targetRep',1);const seal=result()
 change('goal',2);change('s2',3);change('targetRep',4);change('p2',20700);change('r2',100)
 const noRate=result()
 change('avg',150);change('xp',600);const gloves=result()
 change('xp',450);const last=result()
 change('xp',150);const later=result()
 change('s2',4);const ready=result()
 return {short,tied,enough,boots,done,rank,seal,noRate,gloves,last,later,ready}
},{level:49})
assert.match(plans.short,/1,000.*10 matches.*4 matches.*reach 50/s)
assert.match(plans.tied,/reach 50/)
assert.match(plans.enough,/2 matches left.*Leather Girdle/s)
assert.match(plans.boots,/Revered.*Leather Boots.*movement speed/s)
assert.match(plans.done,/Target met/)
assert.match(plans.rank,/one Arathi Basin match.*Rank 5.*reputation/s)
assert.match(plans.seal,/Friendly.*Defiler’s Talisman/s)
assert.doesNotMatch(plans.noRate,/matches before 50/)
assert.match(plans.gloves,/300 reputation.*3 matches.*From level 50.*Raider Gloves.*4 matches before 50/s)
assert.match(plans.last,/3 matches before 50/)
assert.match(plans.later,/remaining reputation after leveling/)
assert.match(plans.ready,/Target met.*Wait until 50/)
for(const name of ['noRate','gloves','last','later','ready'])assert.doesNotMatch(plans[name],/matches left to use|Meets level requirement|From level 60/)
console.log(count+' combinations passed for levels 40–49. Also checked four races, tasks, the Rune, belt scores, rank and reputation goals, glove eligibility and XP boundaries.')
