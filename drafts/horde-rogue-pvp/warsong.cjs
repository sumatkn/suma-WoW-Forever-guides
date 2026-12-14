const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--disable-gpu']});
 try{
  for(const width of [1280,360]){
   const errors=[];
   const p=await browser.newPage({viewport:{width,height:width===360?810:940},offline:true});
   p.setDefaultTimeout(6000);
   p.on('pageerror',e=>errors.push(e.message));
   await p.goto(pathToFileURL(__dirname+'/../../dist/horde-rogue-pvp.html').href);
   const by=id=>p.locator('#'+id),read=id=>by(id).innerText();
   const fit=async()=>assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
   const level=async n=>{await by('level').fill(String(n));await by('level').blur();await fit()};
   const shot=async id=>by(id).screenshot({path:'ws-'+id+'-'+width+'.png'});
   await by('brackets').getByRole('button',{name:'10–19'}).click();
   assert.equal(await by('level').inputValue(),'10');
   assert.deepEqual(await by('warsongPath').locator(':scope > section').evaluateAll(els=>els.map(e=>e.id)),['train','fight','wsRewards','wsExit']);
   assert.ok(await p.evaluate(()=>document.querySelector('#wsExit').compareDocumentPosition(document.querySelector('#priority'))&Node.DOCUMENT_POSITION_FOLLOWING));
   assert.match(await read('firstAction'),/Sap.*Sprint.*Dual Wield.*Warsong Gulch/);
   assert.match(await read('next'),/Warsong Gulch.*Honored.*9,000/s);
   await shot('levelGuide');await shot('train');
   for(const race of ['Orc','Troll','Windshaper','Undead']){
    await by('race').selectOption(race);
    assert.match(await read('route'),race==='Undead'?/Undercity.*Kurden Bloodclaw/s:/Orgrimmar.*Brakgul Deathbringer/s);
   }
   for(let n=10;n<20;n++){
    await level(n);
    const fight=await read('fight'),training=await read('train');
    assert.match(training,/Carolyn Ward.*Undercity/);
    const today=[10,12,14,16,18].filter(v=>v<=n).at(-1);
    assert.match(training,new RegExp('Level '+today));
    assert.equal(training.includes('Wrenix'),n>=16);
    assert.equal(training.includes('Poised'),n>=18);
    assert.match(fight,/\/bg.*Sprint.*Sap.*right-click.*Gouge.*Eviscerate/s);
    for(const [name,min] of [['Kick',12],['Garrote',14],['Dirty Deeds',18],['Ambush',18]])assert.equal(fight.includes(name),n>=min,name+' at '+n);
    assert.doesNotMatch(fight,/Cheap Shot|Kidney Shot|Blind|Vanish|Premeditation/);
    assert.equal(await by('plan').getByRole('checkbox').count(),n<18?2:3);
    assert.match(await read('plan'),/Help return the Horde flag.*Check progress toward Grunt/s);
    assert.equal((await read('plan')).includes('Compare my rings'),n>=18);
    assert.equal(await by('plan').getByRole('checkbox').first().getAttribute('data-key'),'c12');
    assert.equal(await by('kit').locator('.row').count(),18);
    assert.doesNotMatch(await read('warsongPath'),/undefined|NaN/);
   }
   await by('edge').getByRole('button',{name:'14',exact:true}).click();
   await by('legacy').selectOption('5');
   assert.match(await read('fight'),/Dirty Deeds/);
   await level(15);assert.match(await read('fight'),/Premeditation/);
   await by('legacy').selectOption('0');await level(19);await by('build').selectOption('1');
   assert.doesNotMatch(await read('fight'),/Dirty Deeds/);
   await by('build').selectOption('0');
   assert.match(await read('route'),/Staying at 19/);
   assert.match(await read('wsRewards'),/Grunt.*1g 50s.*5,250 Honor.*Legionnaire’s Band.*Scout’s Medallion/s);
   assert.match((await read('wsExit')).replaceAll('\u00a0',' '),/no XP lock.*1,050 XP.*8368.*150 reputation.*730 XP.*8389.*100 reputation.*730 XP.*600 XP.*Shenthul/s);
   await shot('fight');await shot('wsRewards');await shot('wsExit');
   for(const b of await p.locator('#wsRewards .item').all()){
    const item=(await b.innerText()).slice(1,-1);
    await b.click();
    assert.ok((await read('info')).includes(item),item);
    if(item.includes('Insignia'))assert.match(await read('info'),/1g \+ 5,250 Honor.*1g 50s \+ 5,250 Honor/s);
    await p.keyboard.press('Escape');
   }
   await p.locator('#warsongPath details').evaluateAll(ds=>ds.forEach(d=>d.open=true));
   await fit();
   assert.match(await read('train'),/Dual Wield.*Kick.*Garrote.*Feint/s);
   await by('s0').selectOption('1');await by('p0').fill('5000');await by('p0').blur();
   assert.match(await read('wsRewards'),/1,000 reputation to Honored/);
   await by('s0').selectOption('2');assert.match(await read('next'),/Honored reached/);
   await by('goal').selectOption('0');await by('targetRep').selectOption('3');
   assert.match(await read('next'),/Revered.*12,000/s);
   await by('rank').selectOption('2');assert.match(await read('wsRewards'),/reached Grunt/);
   await by('plan').getByRole('checkbox').first().check();
   await p.reload();
   assert.equal(await by('plan').getByRole('checkbox').first().isChecked(),true);
   assert.match(await read('wsRewards'),/reached Grunt.*You have Honored/s);
   await by('wsExit').getByRole('button',{name:'Continue to level 20'}).click();
   assert.equal(await by('level').inputValue(),'20');
   assert.ok(await by('warsongPath').isHidden());
   assert.match(await read('firstAction'),/Poisons.*Arathi Basin/);
   await level(9);assert.equal(await p.locator('#starterPath > section').count(),3);
   await level(10);assert.equal(await p.locator('#warsongPath > section').count(),4);
   for(const id of ['train','fight','kit'])assert.equal(await p.locator('[id="'+id+'"]').count(),1);
   assert.deepEqual(errors,[]);console.log(width,'Warsong route, level and talent gates, gear, progress and bracket transitions OK');
   await p.close();
  }
 }finally{await browser.close()}
})();
