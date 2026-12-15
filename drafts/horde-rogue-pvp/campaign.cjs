const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');

// A trainer skill stays at its level even when the talent route or Legacy setting changes.
async function checkTraining({by,read,choose,pick}){
 assert.match(await read('breaks'),/wait until level 10/);
 await choose(29);
 await by('vsWarrior').locator('summary').click();
 assert.doesNotMatch(await read('vsWarrior'),/Kidney Shot/);
 await by('vsWarrior').locator('summary').click();
 await choose(30);
 assert.match(await read('train'),/Kidney Shot Rank 1.*25 Energy/s);
 await by('train').locator('a[href="#vsWarrior"]').click();
 await by('vsWarrior').locator('p').waitFor({state:'visible'});
 assert.match(await read('vsWarrior'),/Kidney Shot.*Hemorrhage/s);
 await pick('build',1);
 assert.ok(await by('vsWarrior').locator('p').isVisible());
 assert.match(await read('vsWarrior'),/Kidney Shot.*Sinister Strike/s);
 assert.match(await read('fight'),/Sinister Strike/);
 await choose(32);
 assert.match(await read('vsWarrior'),/Hemorrhage/);
 // The first point in Improved Sprint used to look like a guaranteed escape.
 await pick('build',2);
 await by('vsMage').locator('summary').click();
 await choose(40);
 assert.match(await read('vsMage'),/ordinary Sprint/);
 await choose(41);
 assert.match(await read('vsMage'),/1\/2.*50%/);
 assert.match(await read('breaks'),/1\/2 at 41, 2\/2 at 42/);
 await choose(42);
 assert.match(await read('vsMage'),/2\/2.*after Frost Nova/);
 await choose(44);
 assert.match(await read('plan'),/Precision 2\/3/);
 await pick('legacy',5);
 await choose(37);
 assert.match(await read('vsMage'),/2\/2.*after Frost Nova/);
 assert.match(await read('train'),/Check your level 36 skills/);
 await pick('build',0);
 assert.match(await read('vsMage'),/ordinary Sprint/);
 await pick('legacy',0);
 await choose(56);
 assert.match(await read('summary'),/Blood Splatter.*Garrote and Rupture/s);
 await choose(60);
 assert.match(await read('plan'),/Improved Poisons 2\/5/);
 await choose(1);
}

(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--disable-gpu']});
 try{
  for(const width of [1280,360]){
   const p=await browser.newPage({offline:true,viewport:{width,height:width===360?810:920}});
   const errors=[];p.on('pageerror',e=>errors.push(e.message));p.setDefaultTimeout(7000);
   await p.goto(pathToFileURL(__dirname+'/../../dist/horde-rogue-pvp.html').href);
   const by=id=>p.locator('#'+id),read=id=>by(id).innerText(),choose=n=>p.evaluate(n=>choose(n),n);
   const fit=async()=>assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
   const shot=async id=>by(id).screenshot({path:'campaign-'+id+'-'+await by('level').inputValue()+'-'+width+'.png'});
   const pick=(id,v)=>by(id).selectOption(String(v));
   const put=async(id,v)=>{await by(id).fill(String(v));await by(id).blur()};
   await checkTraining({by,read,choose,pick});
   await choose(19);await by('wsExit').getByRole('button',{name:'Continue to level 20'}).click();
   assert.equal(await by('level').inputValue(),'20');
   assert.match(await read('train'),/Shenthul.*Tide Razor.*twice.*Fizzule.*Pick Pocket.*Silixiz.*Gallywix.*Cache.*Hinott.*second quest.*Crippling Poison/s);
   assert.match(await read('fight'),/Farm.*10 seconds.*60 seconds/s);
   await shot('train');await shot('levelGuide');
   const sweep=await p.evaluate(()=>{
    const text=id=>$(id).innerText;
    for(let n=20;n<=60;n++){
     choose(n);
     const check=(ok,what)=>{if(!ok)throw Error(what+' at '+n)};
     check(!/undefined|NaN|\[object Object\]/.test(document.body.innerText),'invalid output');
     check(document.documentElement.scrollWidth<=innerWidth,'width');
     check($('purchases').compareDocumentPosition($('priority'))&Node.DOCUMENT_POSITION_FOLLOWING,'route after tool');
     const map=n<30?'Arathi Basin':n<40?'Darkspear Islands':n<60?'Arathi Basin':'Warsong Gulch';
     check(text('next').includes(map)&&text('route').toLowerCase().includes(map.toLowerCase()),'map '+map);
     // Later chapters teach follow-up abilities in a collapsed combat note.
     if(n>=50) $('fight').querySelector('details:not([open]) > summary').click();
     for(const [skill,at] of [['Vanish',22],['Shank',24],['Cheap Shot',26],['Kidney Shot',30],['Blind',34],['Death Mark',40],['Rank 2 costs',44]]){
      check(text('fight').includes(skill)===(n>=at),skill)
     }
     check(text('train').includes('Flash Powder')===(n>=22),'Flash Powder');
     check(text('train').includes('Blinding Powder for Blind')===(n>=34),'Blinding Powder');
     check($('kit').querySelectorAll('.row').length===18,'loadout');
     check($('opponents').querySelectorAll('details').length===9,'opponent list');
     check(document.querySelectorAll('[id=training],[id=train]').length===1,'duplicate training');
     check([...document.querySelectorAll('a[href^="#"]')].every(a=>document.getElementById(a.hash.slice(1))),'link target');
    }
    return '20–60'
   });
   await choose(25);await pick('legacy',5);
   assert.match(await read('summary'),/10 minimum Legacy points/);
   assert.match(await read('fight'),/Hemorrhage/);assert.doesNotMatch(await read('fight'),/Preparation|Cheap Shot/);
   await choose(26);
   assert.match(await read('fight'),/Preparation/);assert.match(await read('fight'),/Cheap Shot/);
   await pick('build',1);assert.doesNotMatch(await read('fight'),/Hemorrhage/);await pick('build',0);
   const readFollowUp=async()=>{
    await by('fight').locator('summary').filter({hasText:'Shank, Vanish and follow-up attacks'}).click();
    return read('fight');
   };
   await choose(35);assert.match(await readFollowUp(),/Death Mark/);
   await pick('legacy',0);assert.doesNotMatch(await readFollowUp(),/Death Mark/);
   await choose(38);await shot('fight');await choose(39);await by('purchases').getByRole('button',{name:'Continue to level 40'}).click();
   assert.match(await read('next'),/Arathi Basin.*Honored/s);await choose(44);await shot('fight');
   await choose(51);await pick('goal','rank');
   assert.match(await read('next'),/Arathi Basin/);assert.doesNotMatch(await read('fight'),/bunker/i);
   await pick('goal',3);await pick('targetRep',4);
   assert.match(await read('next'),/Alterac Valley.*42,000.*Don Julio/s);assert.match(await read('fight'),/bunker.*Smith Regzar/s);
   assert.ok(await by('xp').isDisabled());await shot('levelGuide');await pick('goal','auto');
   await choose(29);await pick('s1',0);await put('p1',2000);await put('r1',100);await put('xp',600);await put('avg',150);
   assert.match(await read('next'),/1,000.*10 matches.*4 matches/s);
   await choose(30);assert.equal(await by('xp').inputValue(),'');assert.equal(await by('avg').inputValue(),'');
   await choose(29);assert.equal(await by('xp').inputValue(),'600');assert.equal(await by('avg').inputValue(),'150');
   await pick('goal',0);assert.equal(await by('avg').inputValue(),'');await pick('goal','auto');assert.equal(await by('avg').inputValue(),'150');
   await pick('s1',1);assert.equal(await by('p1').inputValue(),'0');
   await choose(55);await p.evaluate(()=>showArmor());
   const cart=by('armorCart'),buy=id=>cart.locator('[data-piece="'+id+'"]').check();
   await buy(272608);await buy(272475);
   assert.match(await cart.innerText(),/13,850 Honor.*10 Arathi Basin marks.*10 Darkspear Islands marks/);
   await buy(275243);assert.match(await cart.innerText(),/15,350 Honor.*1 beyond current/);
   await choose(60);await pick('rank',9);
   assert.doesNotMatch(await cart.innerText(),/beyond current/);
   await shot('purchases');await shot('armorCart');await fit();
   await by('plan').getByRole('checkbox').first().check();
   await p.reload();assert.equal(await by('level').inputValue(),'60');assert.equal(await by('plan').getByRole('checkbox').first().isChecked(),true);
   assert.equal(await p.locator('#armorCart input:checked').count(),3);
   assert.match(await read('firstAction'),/flag return/);
   await p.evaluate(()=>{for(const d of document.querySelectorAll('details'))d.open=true});
   await fit();await by('sourceSearch').fill('Hinott');assert.match(await read('links'),/Hinott/);assert.doesNotMatch(await read('links'),/Darkspear/);
   for(const [id,item,amount] of [['twing',20190,'7g 17s 83c'],['frostList',19325,'75g 55s 0c'],['wsg',19587,'selected'],['raiderShop',272105,'selected']]){
    await by(id).locator('[data-purchase="'+item+'"]').check();
    assert.ok((await by(id).locator('output').innerText()).includes('1 selected'));
    assert.ok((await by(id).locator('output').innerText()).includes(amount));
   }
   await choose(9);await choose(20);await choose(51);await choose(60);await fit();
   assert.deepEqual(errors,[]);console.log(width,sweep,'campaign, builds, goals, shopping, persistence, links and navigation passed');
   await p.close();
  }
 }finally{await browser.close()}
})();
