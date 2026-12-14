// Levels 50–59 only. Exercise the built lesson with a minimal document.
// These checks do not run a browser or verify live game behavior.
'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs')
const path=require('node:path')
const run=require('./route-logic.cjs')
const source=fs.readFileSync(path.join(__dirname,'../../dist/horde-rogue-pvp.html'),'utf8')
const test=(fn,settings={})=>run(fn,source,require('./talent-rules.json'),{level:50,...settings})
const read=()=>Object.fromEntries(['firstAction','route','plan','train','fight','purchases','next','rankLimits','shopping'].map(id=>[id,$(id).innerHTML]))
const start=test(read)
assert.match(start.firstAction,/Kidney Shot Rank 2.*Crippling Poison II.*Arathi Basin.*Farm.*Rank Points/s)
assert.match(start.route,/Deze Snowbane.*Sir Malory Wheeler.*Hammerfall.*weekly cap.*one match.*Players report a Rank 7 limit.*opens at 51/s)
assert.match(start.fight,/gray.*10 seconds.*60 seconds.*half blue.*solid blue/s)
assert.match(start.next,/Honored.*9,000.*Leather Girdle/s)
assert.doesNotMatch(start.next,/About [0-9]+ matches/)
const automatic=test(read,{level:51})
assert.match(automatic.firstAction,/Arathi Basin.*Farm/)
assert.match(automatic.route,/Warsong Gulch.*Darkspear Islands.*50–59.*60 players queue separately.*Mantle.*Walkers.*Alterac Valley opens at 51.*51–60.*no Rank Points/s)
assert.match(automatic.plan,/Farm.*Defilers/s)
assert.doesNotMatch(automatic.fight+automatic.plan+automatic.next,/Frostwolf|bunker|Alterac Valley/i)
assert.match(automatic.next,/Arathi Basin.*Honored.*9,000.*Leather Girdle/s)
const valley=test(read,{level:51,goal:'3'})
assert.match(valley.route,/Levels 51–60.*no Rank Points.*Marshal.*Vanndar.*Kartra Bloodsnarl.*Grizzle Halfmane/s)
assert.match(valley.fight,/Stonehearth Bunker.*10 seconds.*Damage interrupts.*four minutes.*retake.*start the assault again.*Icewing Bunker.*Iceblood Tower.*10 uninterrupted seconds/s)
assert.match(valley.fight,/Playing solo.*level 60.*With a partner.*stairs.*flag.*20.*Smith Regzar.*Enemy Booty.*More Booty!.*disappear.*20 minutes.*graveyards and mines/s)
assert.match(valley.next,/Alterac Valley.*Honored.*9,000.*Pendant/s)
assert.match(valley.purchases,/Honored.*55 Frostwolf Legionnaire’s Pendant.*Jekyll Flandring/s)
const middle=test(read,{level:55})
assert.match(middle.purchases,/Honored with Frostwolf Clan.*Frostwolf Legionnaire’s Pendant.*Jekyll Flandring.*Lady Palanseer.*13,850 Honor.*Darkspear Islands.*Arathi Basin/s)
assert.doesNotMatch(test(read,{level:57}).route,/Voggah Deathgrip/)
const quest=test(read,{level:58})
assert.match(quest.route,/Optional Alterac Valley quest.*Voggah Deathgrip.*The Battle for Alterac.*Vanndar Stormpike.*Hero of the Frostwolf/s)
assert.match(quest.purchases,/Leather Girdle.*Leather Boots.*28 Stamina/s)
const budget=test(read,{level:55,goal:'3'})
assert.match(budget.purchases,/15 Stamina.*18 Attack Power.*7g 16s 48c.*Don Julio.*75g 55s.*Lady Palanseer.*40 Attack Power.*13,850 Honor.*10 Darkspear Islands.*10 Arathi Basin.*third set piece.*wrist and waist.*18,350 Honor.*20 Arathi Basin.*10 Darkspear Islands/s)
const late=test(read,{level:59})
assert.match(late.firstAction,/Arathi Basin.*Frostwolf/s)
assert.match(late.route,/Warsong Gulch.*Darkspear Islands.*separate games.*no XP lock/s)
assert.match(late.purchases,/Rutherford Twing.*693–847.*34 Attack Power.*28 Stamina.*3 seconds of Sprint and the 40 Attack Power bonus.*Conquering Arathi Basin.*150 or 100.*2,000 XP.*6,400 XP/s)
assert.match(late.next,/Arathi Basin.*Honored.*9,000/)
assert.match(late.purchases,/100 reputation.*three marks.*59 and 60.*queue time.*reported Rank 7.*Field of Honor.*60/s)
const explicit=test(read,{level:59,goal:'3',targetRep:'4'})
assert.match(explicit.next,/Alterac Valley.*42,000.*Don Julio/s)
assert.match(explicit.purchases,/Enemy Booty.*6,600 XP.*smaller maps first/)
assert.match(test(read,{level:58,goal:'3',targetRep:'3'}).next,/From level 60.*Glacial Blade.*Keep your current gear/s)
assert.match(test(read,{level:55,goal:'3',s3:2}).next,/Exalted.*33,000.*Don Julio/s)
assert.match(test(read,{level:59,s1:2}).next,/Revered.*12,000.*Boots/s)
assert.match(test(read,{level:55,goal:'rank',rank:7}).plan,/Horde Battle Standard/)
for(const race of ['Orc','Troll','Undead','Windshaper']){
 const result=test(read,{race,level:56})
 assert.match(result.train,race==='Undead'?/Carolyn Ward/:/Shenthul/)
 assert.match(result.train,/Eviscerate Rank 8.*Death Mark Rank 3.*Wound Poison IV.*Flash Powder.*Blinding Powder for Blind.*2 Essence of Agony.*Hinott/s)
 assert.ok(result.fight.includes('Playing as '+race))
}
const trial=test(read,{level:51,goal:'rank',c50:true,c51:true,c52:true})
assert.doesNotMatch(trial.plan+trial.next+trial.fight,/Frostwolf|bunker|Alterac Valley/i)
assert.match(trial.plan,/Rank Points.*checked.*data-key="c52"/s)
assert.equal(trial.plan.match(/checked data-key/g).length,1)
const revisit=test(read,{level:51,goal:'rank',rankTrial50:true,farm50:true,c52:false})
assert.equal(revisit.plan.match(/checked data-key/g).length,2)
assert.match(revisit.purchases,/Horde rank.*Sergeant.*Brave Stonehide.*4,500 Honor|Horde rank.*Sergeant.*4,500 Honor.*Brave Stonehide/s)
assert.match(explicit.route,/Stay in the Valley.*Armor Scraps/s)
for(const goal of ["0","2","rank"])assert.doesNotMatch(test(read,{level:50,goal}).purchases,/At 51, follow your team into Alterac Valley/)
const changes=test(()=>{
 function change(id,v){$(id).value=String(v);$(id).onchange()}
 const rows=[]
 function record(){rows.push([$('firstAction').textContent,$('plan').innerHTML,$('next').textContent,$('xp').disabled,$('avg').value])}
 change('goal',3);record()
 choose(51);record()
 change('goal','rank');record()
 change('goal',0);change('avg',125);record()
 change('goal',2);record()
 change('goal',0);record()
 change('goal','auto');record()
 return rows
},{bunker50:true,outriders50:true})
assert.match(changes[0][0],/opens at 51.*Arathi Basin/)
assert.match(changes[0][2],/opens at 51.*Farm/)
assert.doesNotMatch(changes[0][1],/bunker/)
assert.match(changes[1][1],/checked data-key="bunker50"/)
assert.doesNotMatch(changes[2][1],/checked data-key/)
assert.match(changes[3][1],/checked data-key="outriders50"/)
assert.doesNotMatch(changes[4][1],/checked data-key/)
assert.equal(changes[4][4],'')
assert.equal(changes[5][4],'125')
assert.match(changes[6][0],/Arathi Basin/)
assert.doesNotMatch(changes[6][1],/Frostwolf|bunker/)
assert.deepEqual(changes.map(a=>a[3]),[true,true,true,false,false,false,false])
for(const games of [4,10,12]){
 const estimate=test(read,{level:59,s1:1,p1:5000,r1:100,xp:games*150,avg:150}).next
 assert.match(estimate,/1,000.*10 matches/)
 assert.match(estimate,games>10?/2 matches left to use/:/reach 60 before equipping/)
}
const matrix=test(()=>{
 const maps=['Warsong Gulch','Arathi Basin','Darkspear Islands','Alterac Valley']
 const queues=['Mor’shan','Deze Snowbane','Ratchet','Kartra Bloodsnarl']
 const jobs=['tunnel','Blacksmith','Camp','Stonehearth']
 const shops=['Kelm Hargunth','Rutherford Twing','Creeg Bothunk','Jekyll Flandring']
 const factions=['Warsong Outriders','The Defilers','Darkspear Raiders','Frostwolf Clan']
 const text=id=>$(id).textContent
 let count=0
 for(let n=50;n<=59;n++)for(let build=0;build<=2;build++)for(let r=0;r<=5;r++){
  $('legacy').value=String(r);$('build').value=String(build)
  for(const goal of ['auto','rank','0','1','2','3']){
   $('goal').value=goal;choose(n)
   const f=goal==='auto'||goal==='rank'||(n===50&&goal==='3')?1:Number(goal)
   const check=(v,msg)=>{if(!v)throw Error([n,build,r,goal,msg].join(' '))}
   for(const id of ['firstAction','route','fight','plan','shopping','next'])check(text(id).includes(maps[f]),id)
   check(text('route').includes('Voggah Deathgrip')===(n>=58&&(f===3||goal==='auto')),'quest gate')
   check(text('fight').includes('Stonehearth Bunker')===(f===3),'Valley tactics')
   check($('xp').disabled===(goal==='3'||goal==='rank'),'XP controls')
   check(text('route').includes(queues[f])&&text('fight').includes(jobs[f]),'queue or tactics')
   check(text('purchases').startsWith(goal==='rank'?'Horde rank':factions[f]),'spending')
   check(text('purchases').includes(shops[f]),'vendor')
   check(text('plan').includes(goal==='rank'||(n===50&&goal==='auto')?'Rank Points':factions[f]),'checklist')
   check(($('plan').innerHTML.match(/data-key=/g)||[]).length===3,'tasks')
   check(($('kit').innerHTML.match(/<div class=row>/g)||[]).length===18,'slots')
   check($('bar').value===Math.min(51,n-9+r),'points')
   const fight=text('fight'),train=text('train')
   for(const skill of ['Cheap Shot','Kidney Shot','Hemorrhage','Shank','Rank 2 costs','Vanish','Preparation','Blind','Gouge'])check(fight.includes(skill),skill)
   check(fight.includes('Death Mark')===(build!==2),'Death Mark')
   check(fight.includes('Boot Knife 5/5')===(build!==2),'Boot Knife')
   check(fight.includes('Improved Sprint 2/2')===(build===2),'Sprint')
   check(fight.includes('Cold Blood')===(n+r>=[57,60,60][build]),'Cold Blood')
   check(train.includes('Death Mark Rank 3')===(build!==2&&n>=56),'mark training')
   check(train.includes('Wound Poison IV')===(n>=56),'poison rank')
   check(train.includes('Crippling Poison II')&&train.includes('Flash Powder')&&train.includes('Blinding Powder for Blind'),'supplies')
   check(!/undefined|NaN|\[object Object\]/.test(['firstAction','route','fight','train','purchases','plan','kit','next','shopping'].map(text).join(' ')),'invalid output')
   count++
  }
 }
 return count
})
assert.equal(matrix,1080)
console.log(matrix+' scoped cases passed (50–59 × 3 builds × 6 Talented settings × 6 goals), plus direct entry, saved tasks, switches, gear and XP checks.')
