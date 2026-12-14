const {chromium}=require('playwright');
const {strict:assert}=require('assert');
(async()=>{
const b=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:['--disable-gpu']});
try{
for(let width of [1280,360]){
 const p=await b.newPage({viewport:{width,height:width===360?820:930},offline:true});
 const errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.goto(require('url').pathToFileURL(__dirname+'/../../dist/horde-rogue-pvp.html').href);
 assert.deepEqual(errors,[]);
 const by=id=>p.locator('#'+id), read=id=>by(id).innerText();
 const fit=async()=>assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'horizontal overflow at '+width);
 assert.equal(await p.evaluate(()=>D.fundamentals.stops.every(([l,f,,standing,id])=>D.items.some(row=>row[3]===id&&row[0]<=l&&row[1]===f&&row[2]===standing))),true);
 assert.equal(await by('level').inputValue(),'1');assert.equal(await by('legacy').inputValue(),'0');
 assert.match(await read('firstAction'),/Sinister Strike.*Eviscerate.*Warsong Gulch/s);
 assert.match(await read('next'),/Warsong Gulch/);await fit();
 await p.screenshot({path:'first-'+width+'.png'});
 await p.fill('#level','20');await by('level').blur();
 assert.match(await read('firstAction'),/Poisons.*Arathi Basin/);assert.match(await read('plan'),/At 26, train Cheap Shot/);
 assert.doesNotMatch(await read('fight'),/Cheap Shot/);
 await p.locator('#buildAdvice summary').click();await fit();
 for(let i of [1,2,0]){
  await by('buildChoices').getByRole('button').nth(i).click();
  assert.equal(await by('build').inputValue(),String(i));assert.match(await read('summary'),[/All-round PvP/,/Questing/,/Flag pursuit/][i]);
  await p.locator('a[href="#stats"]').first().click();
  await p.waitForFunction(()=>document.getElementById('stats').open);
  const scores=[['18.15','19.25'],['16.65','15.95'],['17.65','18.15']][i];for(let s of scores)assert.ok((await read('weights')).includes(s),s);
  await fit();assert.equal(await p.locator('#weights tbody tr').count(),7);
  if(!i)await by('stats').screenshot({path:'stats-'+width+'.png'});
 }
 await p.locator('#weights .item').first().click();assert.match(await read('info'),/Legionnaire’s Band/);await p.keyboard.press('Escape');
 await p.locator('a[href="#bgAdvice"]').first().click();await p.waitForFunction(()=>document.getElementById('bgAdvice').open);
 await fit();assert.match(await read('bgAdvice'),/51–60/);await by('bgAdvice').screenshot({path:'bgs-'+width+'.png'});
 for(let [n,l] of [19,29,39,49,59].entries()){
  await p.locator('#stops .tiny button').nth(n).click();assert.equal(await by('level').inputValue(),String(l));
  assert.match(await read('route'),new RegExp('Staying at '+l));
  assert.ok((await read('next')).includes(['Warsong Gulch','Arathi Basin','Darkspear Islands','Arathi Basin','Arathi Basin'][n]));
  await p.locator('#stops .item').nth(n).click();assert.ok((await read('info')).includes('Level '+(l-1)));await p.keyboard.press('Escape');await fit();
 }
 await by('build').selectOption('2');await by('legacy').selectOption('3');await p.reload();
 assert.equal(await by('level').inputValue(),'59');assert.equal(await by('build').inputValue(),'2');assert.equal(await by('legacy').inputValue(),'3');
 assert.match(await read('firstAction'),/Frostwolf/);assert.match(await read('firstAction'),/Arathi Basin/);
 await p.evaluate(()=>choose(60));assert.match(await read('firstAction'),/Warsong Gulch/);assert.ok(!(await read('next')).includes('Relentless Raider'));
 assert.deepEqual(await p.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)),[]);
 assert.deepEqual(errors,[]);console.log(width,'fundamentals, weights, stop links, return visit OK');await p.close();
}
}finally{await b.close()}
})();