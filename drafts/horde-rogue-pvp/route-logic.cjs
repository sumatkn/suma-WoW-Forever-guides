// Fast offline route checks. This minimal document exercises the compiled script.
// Run the Playwright tests separately for browser interactions and layout.
'use strict'
const fs=require('node:fs')
const path=require('node:path')
const run=(checks,source,rules,saved={})=>{
 const code=source.split('<script>')[1].split('</script>')[0]
 const els={},defaults={race:'Orc',build:'0',legacy:'0',level:'1',rank:'0',eng:'0',goal:'auto',targetRep:'0',filter:'0',sampleType:'Regular',sampleMap:'0'}
 function node(id=''){
  return {id,hidden:['starterPath','warsongPath','campaignPath'].includes(id),value:defaults[id]||'0',dataset:{},classList:{remove(){},toggle(){}},selectedIndex:0,children:[],open:false,style:{},
  get textContent(){return (this.html||'').replace(/<[^>]+>/g,'')},set textContent(v){this.html=v},get innerHTML(){return this.html||''},set innerHTML(v){this.html=v;this.sub={}},
  insertAdjacentHTML(dir,s){this.html=dir==='afterbegin'?s+this.innerHTML:this.innerHTML+s},addEventListener(){},before(){},after(){},scrollIntoView(){},append(){},insertBefore(){},setAttribute(){},showModal(){this.open=true},close(){this.open=false},querySelector(s){this.sub??={};return this.sub[s]??=node()},querySelectorAll(s){this.sub??={};return this.sub['*'+s]??=Array.from(this.innerHTML.matchAll(/<input[^>]*data-(piece|purchase)="(\d+)"[^>]*>/g),a=>{let n=node();n.dataset[a[1]]=a[2];n.checked=a[0].includes('checked');return n})}}
 }
 let all=[...Object.keys(defaults),'xp','avg','minutes','gained','games',...[0,1,2,3].flatMap(i=>['s'+i,'p'+i,'r'+i])]
 let doc={getElementById:id=>id?(els[id]??=node(id)):null,querySelectorAll:s=>all.map(x=>doc.getElementById(x)),createComment:()=>node(),addEventListener(){}}
 let f=new Function("document","location","window","localStorage","rules",code+"\nreturn ("+checks+")()")
 return f(doc,{hash:''},{addEventListener(){}},{getItem(){return JSON.stringify(saved)},setItem(){}},rules)
}

const checks=()=>{
 const ok=(v,m)=>{if(!v)throw Error(m)},txt=id=>$(id).textContent
 let count=0
 for(let a=0;a<3;a++)for(let r=0;r<6;r++)for(let l=1;l<=60;l++){
  $('legacy').value=String(r);$('build').value=String(a);choose(l)
  const here=[a,r,l].join(',')+' ', note=txt('fight'),points=Math.max(0,Math.min(51,l-9+r))
  ok($('bar').value===points,here+'allocated');ok(txt('summary').includes((r?5+r:0)+' minimum Legacy'),here+'legacy')
  ok(note.includes('Death Mark')===(a!==2&&l>=40+2*a-r),here+'Death Mark')
  if(l>=20) {
   const next=txt('next'),map=l<30?'Arathi Basin':l<40?'Darkspear Islands':l<=50||l===59?'Arathi Basin':l<60?'Alterac Valley':'Warsong Gulch'
   ok(next.includes(map)&&txt('route').includes(map),here+'map '+next.slice(0,46))
   for(let [skill,at] of [['Cheap Shot',26],['Shank',24],['Kidney Shot',30],['Vanish',22],['Blind',34],['Hemorrhage',a===1?32-r:30-r],['Preparation',a===1?33-r:31-r]])ok(note.includes(skill)===(l>=at),here+skill)
   ok(txt('train').includes('Flash Powder')===(l>=22),here+'Flash powder')
   ok(txt('train').includes('Blinding Powder for Blind')===(l>=34),here+'Blind')
   ok(txt('plan').includes('points'),here+'grammar')
   ok(!/undefined|NaN|\[object Object\]/.test(['train','fight','next','purchases','kit','plan','order','route','firstAction'].map(txt).join(' ')),here+'invalid')
  }
  if(l>=10)ok(($('kit').innerHTML.match(/<div class=row>/g)||[]).length===18,here+'kit')
  if(l===60){
   const rows=Array.from($('order').innerHTML.matchAll(/<span class="[^"]+">([^<]+) · ([\d–]+)<\/span><br><small>([^<]+?) · /g))
   let sum=[0,0,0],spent={}
   for(const [,n,rng,tree] of rows){
    let k=['Assassination','Combat','Subtlety'].indexOf(tree),span=rng.split('–').map(Number),[tier,max]=rules.trees[k][n],gate=rules.requires[n]
    ok(sum[k]>=5*(tier-1)&&span[0]===(spent[n]||0)+1&&span.at(-1)<=max,here+'points '+n)
    ok(!gate||spent[gate[0]]>=gate[1],here+'prereq '+n)
    spent[n]=span.at(-1);sum[k]+=spent[n]-span[0]+1
   }
   ok(sum.join('/')===builds[a][1]&&txt('plan').includes(sum.join(' / ')),here+'split '+sum)
  }
  count++
 }
 let dialogs=0;for(let i=0;i<D.items.length;i++){preview(i);ok($('tip').open&&$('info').innerHTML.includes('item='+D.items[i][3]),'dialog '+i);$('tip').close();dialogs++}
 const select=(id,v)=>{$(id).value=String(v);$(id).onchange()}
 choose(51);select('goal','rank');ok(!txt('next').includes('Alterac Valley')&&!txt('fight').includes('bunker'),'rank goal')
 select('goal',3);select('targetRep',4);ok(txt('next').includes("Don Julio")&&txt('fight').includes('bunker'),'Frostwolf')
 select('goal','auto');choose(29);select('p1',2000);select('r1',100);select('xp',600);select('avg',150);ok(/1,000.*10 matches.*4 matches/.test(txt('next')),'estimate '+txt('next'))
 choose(30);ok(!$('xp').value&&!$('avg').value,'new bracket')
 choose(29);ok(+$('xp').value===600&&+$('avg').value===150,'saved level')
 select('goal',0);ok(+$('xp').value===600&&!$('avg').value,'map average')
 select('goal','auto');ok(+$('avg').value===150,'restored average')
 select('s1',1);ok(+$('p1').value===0,'standing reset');choose(19);select('s0',2);ok(txt('next').includes('Honored reached'),'Honored')
 select('goal',0);select('targetRep',3);ok(txt('next').includes('12,000'),'explicit')
 select('goal','auto');choose(55)
 for(let id of [272475,272608,275243]){let b=$('armorCart').querySelectorAll('input').find(x=>x.dataset.piece===String(id));b.checked=true;b.onchange()}
 ok($('armorCart').querySelector('output').textContent.includes('15,350 Honor'),'armor price')
 choose(60);select('rank',9);ok(!$('armorCart').querySelector('output').textContent.includes('beyond current'),'seal gate')
 for(let [id,key] of [['twing',20190],['frostList',19325],['wsg',19587],['raiderShop',272105]]){
  const b=$(id).querySelectorAll('input').find(x=>+x.dataset.purchase===key);b.checked=true;b.onchange()
  ok($(id).querySelector('output').textContent.includes(coin(D.items.find(a=>a[3]===key)[7])),'cart '+id)
 }
 ok(!txt('links').includes('undefined'),'source labels')
 return {count,dialogs,verified:'allocation, skills, eligibility, goals, mark budgets, four faction totals'}
}
module.exports=run
if(require.main===module){
 const html=fs.readFileSync(path.join(__dirname,'../../dist/horde-rogue-pvp.html'),'utf8')
 console.log(run(checks,html,require('./talent-rules.json')))
}
