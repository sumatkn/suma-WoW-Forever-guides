// Offline browser checks for the 50–59 chapter only. Run with Playwright and a Chromium browser.
'use strict'
const {chromium}=require('playwright')
const assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs')
;(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,headless:true,args:['--disable-gpu','--disable-background-networking']})
 try{
  for(const width of [1280,360]){
   const page=await browser.newPage({viewport:{width,height:width===360?810:920},offline:true})
   const errors=[]
   page.on('pageerror',e=>errors.push(e.message))
   page.setDefaultTimeout(5000)
   await page.goto(pathToFileURL(__dirname+'/../../dist/horde-rogue-pvp.html').href)
   const el=id=>page.locator('#'+id),read=id=>el(id).innerText()
   const pick=goal=>el('goal').selectOption(String(goal))
   const level=async n=>{await el('level').fill(String(n));await el('level').blur()}
   const task=key=>page.locator('#plan input[data-key="'+key+'"]')
   async function verify(n,goal,map){
    const label=[width,n,goal,map].join(' ')
    assert.equal(await el('level').inputValue(),String(n),label)
    const result=await page.evaluate(()=>{
     const blocks=['firstAction','route','plan','train','fight','purchases','next','shopping']
     const content=Object.fromEntries(blocks.map(id=>[id,document.getElementById(id).innerText]))
     const missing=blocks.flatMap(id=>Array.from(document.querySelectorAll('#'+id+' a[href^="#"]')).filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash))
     return {content,missing,width:document.documentElement.scrollWidth}
    })
    const c=result.content
    assert.deepEqual(result.missing,[],label)
    assert.ok(result.width<=width,label+' overflow '+result.width)
    for(const key of ['firstAction','route','plan','fight','next','shopping'])assert.ok(c[key].toLowerCase().includes(map.toLowerCase()),label+' '+key+' '+c[key].slice(0,150))
    assert.doesNotMatch(Object.values(c).join(' '),/undefined|NaN|\[object Object\]/)
    assert.equal(c.fight.includes('Stonehearth Bunker'),map==='Alterac Valley',label)
    assert.equal(c.route.includes('Voggah Deathgrip'),n>=58&&(goal==='auto'||map==='Alterac Valley'),label)
    assert.equal(await el('xp').isDisabled(),goal==='3'||goal==='rank',label)
    if(goal==='auto'){
     assert.ok(c.purchases.toLowerCase().includes('the defilers'))
     assert.ok(c.purchases.includes('no XP lock')||c.route.includes('no XP lock'))
     if(n===59)assert.match(c.purchases,/100 reputation.*three marks.*59 and 60.*Field of Honor/s)
     if(process.env.REVIEW_OUTPUT&&width===1280)fs.writeFileSync('read-'+n+'.txt',Object.values(c).join('\n\n'))
    }
   }
   for(let n=50;n<60;n++){
    await level(n)
    await verify(n,'auto','Arathi Basin')
    if(process.env.REVIEW_OUTPUT&&[51,58,59].includes(n))await el(n===59?'purchases':'levelGuide').screenshot({path:'read-'+n+'-'+width+'.png',animations:'disabled'})
   }
   for(const n of [50,51,55,57,58,59]){
    await level(n)
    for(const [goal,map] of [['rank','Arathi Basin'],['0','Warsong Gulch'],['1','Arathi Basin'],['2','Darkspear Islands'],['3',n===50?'Arathi Basin':'Alterac Valley']]){
     await pick(goal)
     await verify(n,goal,map)
    }
    await pick('auto')
   }
   await level(50)
   await pick('3')
   assert.match(await read('next'),/opens at 51/)
   await level(51)
   await verify(51,'3','Alterac Valley')
   await task('bunker50').check()
   await page.reload()
   await verify(51,'3','Alterac Valley')
   assert.ok(await task('bunker50').isChecked())
   await pick('auto')
   await verify(51,'auto','Arathi Basin')
   assert.ok(!(await task('farm50').isChecked()))
   await page.reload()
   await verify(51,'auto','Arathi Basin')
   await level(55)
   const item=page.locator('#purchases button.item').filter({hasText:'Frostwolf Legionnaire'}).first()
   await item.click()
   assert.match(await read('info'),/Frostwolf Legionnaire/)
   await page.keyboard.press('Escape')
   await level(59)
   await el('s1').selectOption('1')
   for(const [id,val] of [['p1','5000'],['r1','100'],['xp','600'],['avg','150']]){
    await el(id).fill(val)
    await el(id).blur()
   }
   assert.match(await read('next'),/10 matches.*4 matches.*reach 60 before equipping/s)
   assert.deepEqual(errors,[])
   console.log('Passed offline at '+width+' px, all ten defaults, 30 selected goals, reloads, tooltip and XP example.')
   await page.close()
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
