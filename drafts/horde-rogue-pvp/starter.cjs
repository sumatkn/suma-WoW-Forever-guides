const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--disable-gpu']});
 try {
  for(const width of [1280,360]){
   const errors=[];
   const p=await browser.newPage({viewport:{width,height:width===360?810:940},offline:true});
   p.on('pageerror',e=>errors.push(e.message));
   await p.goto(pathToFileURL(__dirname+'/../../dist/horde-rogue-pvp.html').href);
   const by=id=>p.locator('#'+id),read=id=>by(id).innerText();
   const fit=async()=>assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
   const level=async n=>{await by('level').fill(String(n));await by('level').blur();await fit()};
   assert.deepEqual(errors,[]);
   assert.match(await read('fundamentals'),/Forever has no XP lock/);
   assert.match(await read('train'),/Sinister Strike.*Eviscerate/s);
   assert.match(await read('firstAction'),/Sinister Strike.*Eviscerate.*Warsong Gulch/s);
   assert.doesNotMatch(await by('links').textContent(),/undefined/);
   assert.equal(await p.locator('#starterPath > section').count(),3);
   assert.ok(await p.evaluate(()=>document.getElementById('kit').compareDocumentPosition(document.getElementById('priority'))&Node.DOCUMENT_POSITION_FOLLOWING));
   for(let l=1;l<=9;l++){
    await level(l);
    const next=l<4?4:l<6?6:l<8?8:10;
    assert.match(await read('plan'),new RegExp('Next visit at '+next+'\\.'));
    assert.equal(await p.locator('#starterPath .selectedLesson').count(),1);
    const here=await read('firstAction');
    const dest=await p.locator('#route a').first().getAttribute('href');
    assert.equal(dest,l<4?'#train':l<6?'#daggerLesson':l<8?'#fight':l===8?'#evasionLesson':'#kit');
    assert.ok(await p.locator(dest).isVisible());
    if(l<4)assert.doesNotMatch(here,/Gouge|Backstab|Evasion/);
    if(l===4||l===5)assert.match(here,/Backstab.*dagger.*Sinister Strike/);
    if(l===6||l===7)assert.match(here,/Gouge.*Energy/);
    if(l===8)assert.match(here,/Evasion/);
   }
   for(const [race,town,master] of [['Orc','Kaplak','Brakgul'],['Troll','Rwag','Brakgul'],['Undead','Marion Call','Kurden'],['Windshaper','Akeri Duskblade','Brakgul']]){
    await by('race').selectOption(race);await fit();
    assert.ok((await read('route')).includes(town));
    assert.ok((await read('kit')).includes(master));
   }
   await level(5);await by('legacy').selectOption('5');
   assert.match(await read('plan'),/1 talent point.*Master of Deception/);
   assert.match(await read('plan'),/Next visit at 6/);
   await by('legacy').selectOption('0');
   await by('race').selectOption('Undead');
   await by('edge').getByRole('button',{name:'6',exact:true}).click();
   assert.match(await read('fight'),/stops your auto-attack.*four seconds.*55.*Backstab costs 60.*No main-hand dagger.*Sinister Strike/s);
   assert.match(await read('fight'),/Evasion and Eviscerate Rank 2/);
   await by('train').screenshot({path:'firstFight-'+width+'.png'});
   await by('levelGuide').screenshot({path:'opening-'+width+'.png'});
   await by('fight').screenshot({path:'exercise-'+width+'.png'});
   await p.locator('#plan summary').click();
   await by('plan').getByRole('checkbox').first().check();
   await level(9);await p.reload();
   assert.equal(await by('level').inputValue(),'9');assert.equal(await by('race').inputValue(),'Undead');
   assert.equal(await by('plan').getByRole('checkbox',{includeHidden:true}).first().isChecked(),true);
   assert.match(await read('kit'),/off hand.*Sap.*Sprint.*Dual Wield.*Undercity.*Kurden Bloodclaw.*Horde flag.*right-click/s);
   await by('kit').screenshot({path:'handoff-'+width+'.png'});
   await p.getByRole('button',{name:'Continue to level 10'}).click();
   assert.equal(await by('level').inputValue(),'10');assert.match(await read('route'),/Warsong/);
   assert.ok(await by('starterPath').isHidden());assert.equal(await p.locator('#kit .row').count(),18);
   await level(1);await fit();assert.equal(await p.locator('#starterPath > section').count(),3);
   assert.equal(await p.locator('[id=kit]').count(),1);
   assert.deepEqual(errors,[]);console.log(width,'all starter levels, four races, checklist, level 10 and return OK');
   await p.close();
  }
 }finally{await browser.close()}
})();