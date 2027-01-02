// Builds leolee.studio. From the repository's main folder:  node _source/build.mjs
// Writes the pages there. To look first:  node _source/build.mjs --preview <folder>
// Only the frozen desserts, as a private site for the Gelato Studio project:  node _source/build.mjs --preview <folder> --only-frozen
import fs from 'fs';import path from 'path';import {createHash} from 'crypto';import {fileURLToPath} from 'url';
import {recipes} from './recipes/recipes.mjs';
import {drafts} from './drafts/drafts.mjs';
import {recipes as frozen} from './frozen/recipes.mjs';
import {drafts as frozenDrafts} from './frozen/drafts.mjs';
import {tips,credit,tipTries} from './tips.mjs';
import {tags,also,skip,tries,proper} from './search.mjs';
import {menu} from './menu.mjs';
import {inspiration,moved,enjoy} from './inspiration.mjs';
import {balance,support,noteFor} from './balance.mjs';
import {next as plans,makeNext} from './next.mjs';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.join(here,'..');
const pv=process.argv.indexOf('--preview'),preview=pv>0,out=preview?path.resolve(process.argv[pv+1]):root,only=process.argv.includes('--only-frozen');
if(only&&!preview)throw Error('--only-frozen needs --preview <folder>, so it never lands on leolee.studio');
fs.mkdirSync(out,{recursive:true});
const D=[...(only?[]:recipes),...frozen],DRAFTS=[...(only?[]:drafts),...frozenDrafts.map(d=>({...d,kind:'Frozen'}))].sort((a,b)=>new Date(b.draft)-new Date(a.draft)||a.title.localeCompare(b.title));

// A collection with nothing cooked yet still gets a tile. It counts its drafts instead. From eight collections on, the tiles go in two rows.
// The collections on the All recipes page: name, the dish whose picture stands for it, the cooked dishes in it, and the drafts in it.
const C=only?[]:[['Appetizers','pizzetta',['pizzetta','squash-salad','octopus'],['goat-cheese-danbing','octopus-terrine']],
['Soups','golden-soup',['golden-soup','akadashi-bordelaise','sake-clam-soup'],['maitake-akadashi']],
['Beef','ny-strip',['ny-strip','beurre-blanc','tartare','donburi','reverse-sear-ribeye','wagyu-two-ways'],['beef-wellington','beef-tendon-oden']],
['Seafood','bonito-crudo',['bonito-crudo','miso-black-cod','salmon-ochazuke','king-salmon-confit'],['rockfish-mosaic','coconut-curry-salmon','koji-calamari']],
['Chicken','fried-chicken',['fried-chicken'],[]],
['Pasta and rice','seafood-pasta',['seafood-pasta'],['squash-pasta','mushroom-risotto']],
['Drinks','matcha-latte',['matcha-latte','sicilian-coffee','mulled-zinfandel'],[]],
['Sweets','creme-brulee',['creme-brulee','rice-pudding','piped-butter-cookies','apple-oatmeal-cookies'],['toasted-rice-pudding','brown-butter-banana-bread']],
['Garnishes','basil-oil',['basil-oil','garlic-chips','raspberry-gel','pickled-shallot','tomato-oil'],['ginger-scallion-dip','pickled-lemon','pickled-kumquat']],
['Sauces and stocks','veal-stock',['soy-pan-sauce','roast-chicken-stock'],['dashi','veal-stock','blended-consomme','ice-filtered-consomme','peppercorn-sauce','red-wine-sauce']]];
if(frozen.length||frozenDrafts.length)C.push(['Frozen',(frozen[0]||frozenDrafts[0]).id,frozen.map(d=>d.id),frozenDrafts.map(d=>d.id)]);
const ALL=only?(frozen[0]||frozenDrafts[0]).id:'donburi'; // the picture on the "All recipes" tile
const FRONT=only?[...frozen,...frozenDrafts].slice(0,7).map(d=>d.id):['ny-strip','bonito-crudo','seafood-pasta','tartare','pizzetta','matcha-latte','piped-butter-cookies']; // the homepage: the first one is the big one
const IG='<a href="https://www.instagram.com/ymlee616/">@ymlee616</a>';
// A visitor counter. Paste the one line of code from the counter's own site between the quotes, and every page gets it, with the privacy line in the footer.
const COUNTER='';

const webp=f=>{const b=fs.readFileSync(f),t=b.toString('latin1',12,16);
 if(t==='VP8X')return[1+b.readUIntLE(24,3),1+b.readUIntLE(27,3)];
 if(t==='VP8 ')return[b.readUInt16LE(26)&16383,b.readUInt16LE(28)&16383];
 const n=b.readUInt32LE(21);return[1+(n&16383),1+((n>>14)&16383)]};
// Label positions are written for a picture 1500 wide, whatever size the file really is.
// A cooked dish needs its picture. A draft shows one as soon as the file is there.
for(const d of [...D,...DRAFTS]){const f=path.join(root,d.id+'.webp');if(d.draft&&!fs.existsSync(f))continue;d.img=d.id+'.webp';const[w,h]=webp(f);d.iw=1500;d.ih=Math.round(1500*h/w)}
const ids=D.map(d=>d.id);{const all=[...D,...DRAFTS].map(d=>d.id);if(new Set(all).size<all.length)throw Error('Two dishes share an id')}
for(const d of DRAFTS)if(isNaN(new Date(d.draft)))throw Error('No draft date: '+d.id);
// Notes are saved under the step title, and N is counted by step number.
for(const d of [...D,...DRAFTS]){const t=d.S.flatMap(g=>g.slice(1)).map(x=>x[0]);if(new Set(t).size<t.length)throw Error('Two steps share a title: '+d.id);for(const k in d.N||{})if(!t[k-1])throw Error(`No step ${k} in ${d.id}`)}
for(const c of C){for(const i of c[2])if(!ids.includes(i))throw Error('Unknown dish in '+c[0]+': '+i);for(const i of c[3])if(!DRAFTS.some(d=>d.id===i))throw Error('Unknown draft in '+c[0]+': '+i)}
for(const d of [...D,...DRAFTS])if(!C.some(c=>c[2].includes(d.id)||c[3].includes(d.id)))throw Error('In no collection: '+d.id);
if(!only)for(const i of FRONT)if(!ids.includes(i))throw Error('Not a cooked dish, so not for the homepage: '+i);
for(const d of [...D,...DRAFTS])if(!d.al)throw Error('No allergen line: '+d.id);
// Under the description: where the idea came from, and what to enjoy. One pale card.
const more=d=>d.insp||d.enjoy?`\n<div class="more"><button type="button" aria-expanded="false" aria-controls="insp">${d.insp?'Inspiration':'What to enjoy'}</button><div class="card" id="insp" hidden>${d.insp?`<p>${nb(d.insp)}</p>`:''}${d.enjoy?`<p>${d.insp?'<b>What to enjoy.</b> ':''}${nb(d.enjoy)}</p>`:''}</div></div>`:'';
// What the page can do, behind a link next to Start cooking (Leo's ask, 1 January 2027). Only what really works. Keep it to six short lines.
const how=d=>{const timed=/\[\d+\|/.test(JSON.stringify(d.S));return`<div class="card" id="how" hidden>${[
['Change the amounts.',d.fixed?'Switch to oz and °F under Ingredients. The method follows.':'Set the servings, or switch to oz and °F. The method follows.'],
['Go one step at a time.','Tap Start cooking. On most phones, the screen stays on.'],
timed&&['Time it.','Tap a green time and it counts down. You can run several. Keep this page open, or it may not ring.'],
['Take notes.','Tap “Add a note” on any step. There’s more room under Tasting notes, after the last step.'],
['Send them to yourself.','Under Tasting notes, send or download the whole recipe with your notes in it. Until then they’re only in this browser, so do it the same day.'],
['Make it your own.','Copy the recipe, paste it anywhere and change what you like.']].filter(Boolean).map(([a,b])=>`<p><b>${a}</b> ${b}</p>`).join('')}<button type="button" id="copy-recipe">Copy recipe</button><p class="small say" role="status"></p></div>`};
// The sketch: every name opens its note, one at a time. What the sketch doesn't name is listed under the open note.
const notes=d=>{if(!d.notes)return'';const at=d.L.map(l=>noteFor(d.id,l[0],d.notes)),also=d.notes.map((x,i)=>i).filter(i=>!at.includes(i));
return`<div class="bite"><p class="small">Tap a name to see what it does.</p>${d.notes.map(([n,j],i)=>`<div class="card" id="n${i}" hidden><p><b>${n}</b>${nb(j)}</p></div>`).join('')}${also.length?`<div class="also" hidden><span>Not in the sketch:</span>${also.map(i=>`<button type="button" aria-expanded="false" aria-controls="n${i}">${d.notes[i][0]}</button>`).join('')}</div>`:''}</div>`};
if(!only)for(const i in balance){if(![...D,...DRAFTS].some(d=>d.id===i))throw Error('Sketch notes for a dish that isn’t here: '+i);if(balance[i].length<3||balance[i].length>6||balance[i].some(x=>x.length!==2))throw Error('Sketch notes: three to six main characters, as name|what it does: '+i);balance[i].forEach(([n,j],x)=>{const c=j.match(/[.!?](?= |$)/g)?.length||0;if(/\d\s?(g|kg|ml|°C)\b|\d\s?°C/.test(j))throw Error(`Sketch note: no amounts: ${i}, ${n}`);if(c<(x?2:3)||c>4)throw Error(`Sketch note: the lead needs three or four sentences, the rest two to four: ${i}, ${n}`)})}
for(const i in support){if(!balance[i])throw Error('Supporting notes for a dish with no main ones: '+i);support[i].forEach(([n,j])=>{const c=j?.match(/[.!?](?= |$)/g)?.length||0;if(c<1||c>3)throw Error(`Supporting note needs one to three sentences: ${i}, ${n}`)})}
for(const d of [...D,...DRAFTS]){d.balance||=balance[d.id];d.enjoy||=enjoy[d.id];if(!d.balance)continue;d.notes=[...d.balance,...(d.support||=support[d.id]||[])];if(!d.L?.length)throw Error('No names in the sketch: '+d.id);for(const l of d.L)if(noteFor(d.id,l[0],d.notes)<0)throw Error(`“${l[0]}” in the sketch has no note: ${d.id}`);for(const x of d.support)if(!d.L.some(l=>d.notes[noteFor(d.id,l[0],d.notes)]===x))throw Error(`Supporting note with no name in the sketch: ${d.id}, ${x[0]}`);if(!d.enjoy)throw Error('Say what to enjoy: '+d.id)}
if(!only)for(const i in inspiration)if(![...D,...DRAFTS].some(d=>d.id===i))throw Error('Inspiration for a dish that isn’t here: '+i);
for(const d of [...D,...DRAFTS]){d.insp||=inspiration[d.id];if(moved.includes(d.id))d.story=d.story.filter(x=>x[0]!=='Where it came from')}
// The menu line under the title. A frozen dessert can carry its own, as `menu` in its recipe.
for(const d of [...D,...DRAFTS]){d.menu||=menu[d.id];if(!d.menu){const f=[...frozen,...frozenDrafts].some(x=>x.id===d.id);if(!f)throw Error('No menu line: '+d.id);console.warn('No menu line yet: '+d.id)}}

const by=Object.fromEntries(D.map(d=>[d.id,d]));
const nb=s=>s.replace(/(\d)–(\d)/g,'$1\u2060–\u2060$2').replace(/(\d) (?=(g|min|s|h|cm|mm)\b|°C)/g,'$1\u00a0');
// Keeps the last two words of a long title together, so no word ends up alone. Not when they're long, because then they'd run into the picture.
const nt=t=>{const w=t.split(' ');return w.length<4||(w.at(-1)+w.at(-2)).length>11?t:t.replace(/ (\S+)$/,'\u00a0$1')};
// A label: text, x, y, tilt, arrow start x y, arrow tip x y. Optional: 'end' when x is the right edge of the word, and [x,y] to bend the arrow yourself.
const lab=([t,x,y,r,x1,y1,x2,y2,end,q])=>{const a=Math.atan2(y2-y1,x2-x1),L=Math.hypot(x2-x1,y2-y1),[mx,my]=q||[(x1+x2)/2-Math.sin(a)*L*.16,(y1+y2)/2+Math.cos(a)*L*.16],b=Math.atan2(y2-my,x2-mx),p=(d)=>`${(x2-30*Math.cos(b+d)).toFixed(0)} ${(y2-30*Math.sin(b+d)).toFixed(0)}`;return `<text x="${x}" y="${y}"${end?' text-anchor="end"':''} transform="rotate(${r} ${x} ${y})">${t}</text><path d="M${x1} ${y1}Q${mx.toFixed(0)} ${my.toFixed(0)} ${x2} ${y2}M${p(.55)}L${x2} ${y2}L${p(-.55)}"/>`};
const att=s=>s.replace(/<[^>]+>/g,'').replace(/&/g,'&amp;').replace(/"/g,'&quot;');
const SITE='https://leolee.studio/';
// A new ?v= whenever the file changes, so browsers never mix an old script with a new page.
const ver=f=>f+'?v='+createHash('md5').update(fs.readFileSync(path.join(root,f))).digest('hex').slice(0,8);
const head=(title,desc,page,og,data)=>`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${title}</title>
${preview?'':`<meta name="description" content="${att(desc)}"><link rel="canonical" href="${SITE+page}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><meta property="og:title" content="${title}"><meta property="og:description" content="${att(desc)}">${og?`<meta property="og:image" content="${SITE}og-${og}.jpg">`:''}<meta property="og:url" content="${SITE+page}"><meta property="og:type" content="website"><meta name="twitter:card" content="${og?'summary_large_image':'summary'}">
${data?`<script type="application/ld+json">${JSON.stringify(data).replace(/</g,'\\u003c')}</script>
`:''}`}<link rel="stylesheet" href="${ver('site.css')}"></head>`;
const foot=`<footer><div class="w"><a class="mk" href="index.html">Leo Lee</a><span>Instagram ${IG}</span><span>g and °C, or switch to oz and °F.${COUNTER?' This site counts visits. No cookies, and nothing about who you are.':''}</span></div></footer>
<script>{const b=document.querySelector('header'),f=()=>b.classList.toggle('on',scrollY>4);addEventListener('scroll',f,{passive:true});f()}</script>${COUNTER}`;
// The private gelato site: never listed by search engines, says what it is, and links to the public site for anything it doesn't have.
const privately=h=>{const mine=new Set(['index','recipes','tips',...D.map(d=>d.id),...DRAFTS.map(d=>d.id)]);return h.replace('</head>','<meta name="robots" content="noindex,nofollow"></head>').replace('<title>Leo Lee, recipes','<title>Gelato Studio, private').replace(/(<section class="about" id="about"><h2>About<\/h2><div>).*?(<\/div><\/section>)/s,'$1<p>Private. Frozen desserts I’m working on.</p>$2').replace(/>All \d+ recipes<\/a>/,'>All desserts</a>').replace(/href="([a-z0-9-]+)\.html/g,(m,x)=>mine.has(x)?m:`href="https://leolee.studio/${x}.html`)};
const write=(f,t)=>{if(only)t=privately(t);return fs.writeFileSync(path.join(out,f),t)};

// What search engines read: the recipe again, with every part labeled. Cooked dishes only, because a draft isn't tested.
const plain=s=>nb(s).replace(/<[^>]+>/g,'').replace(/\{([\d.]+)\}/g,'$1').replace(/\[\d+\|(.+?)\]/g,'$1').replace(/\*(.+?)\*/g,'$1').replace(/\u2060/g,'').replace(/\u00a0/g,' ');
const mins=t=>{const a=[...t.matchAll(/([\d.]+)(?:–[\d.]+)? (h|min)\b/g)].reduce((s,m)=>s+m[1]*(m[2]=='h'?60:1),0);return /night|day/.test(t)||!a?0:a};
const ld=d=>{const c=C.find(c=>c[2].includes(d.id)),m=mins(d.time);return{'@context':'https://schema.org','@type':'Recipe',name:d.title,description:plain(d.sub),image:[`${SITE}og-${d.id}.jpg`],author:{'@type':'Person',name:'Leo Lee'},recipeCategory:c[0],recipeYield:`${d.base} ${d.unit?d.unit[d.base>1?1:0]:d.base>1?'servings':'serving'}`,...(m?{totalTime:`PT${m>=60?Math.floor(m/60)+'H':''}${m%60?Math.round(m%60)+'M':''}`}:{}),recipeIngredient:d.I.flatMap(g=>g.slice(1)).map(([a,b])=>plain(/^\{?[\d.]/.test(b)?`${b} ${a}`:`${a}, ${b}`)),recipeInstructions:d.S.flatMap(g=>g.slice(1)).map(s=>({'@type':'HowToStep',name:plain(s[0]),text:s.slice(1).map(plain).join(' ')}))}};

// ---------- recipe pages: one layout for cooked dishes and drafts ----------
// The next cook of a dish, when it's worked out, is a full page of its own in the same layout. It isn't in any list. The dish's page links to it.
const NEXT=only?[]:Object.keys(plans).map(i=>makeNext(by[i]||(()=>{throw Error('Next cook for a dish that isn’t cooked: '+i)})(),plans[i]));
for(const d of NEXT){const t=d.S.flatMap(g=>g.slice(1)).map(x=>x[0]);if(new Set(t).size<t.length)throw Error('Two steps share a title: '+d.id)}
for(const d of [...D,...DRAFTS,...NEXT]){const nv=d.draft?'What to watch':'Next cook',og=d.from||(!d.draft||fs.existsSync(path.join(root,`og-${d.id}.jpg`))?d.id:''),todo=NEXT.find(x=>x.from===d.id);
write(d.id+'.html',head(d.title+(d.from?', next cook':'')+(d.draft?' (not cooked yet)':'')+', Leo Lee',plain(d.sub),d.id+'.html',og,d.draft?null:ld(d))+`
<body class="rec${d.draft?' draft':''}"${d.from?` data-after="${d.after}"`:todo?' data-todo':''}>
<header class="w"><a class="mk" href="index.html">Leo Lee</a><nav><a href="recipes.html${d.draft&&!d.from?'#drafts':''}">All recipes</a><a href="#ingredients">Ingredients</a><a href="#method">Method</a><a href="#next-v">${nv}</a></nav></header>
<main>
<section class="hero w${d.img?'':' plain'}"><div>${d.from?'<p class="tag">Next cook, not cooked yet</p>':d.draft?'<p class="tag">Not cooked yet</p>':''}<h1 class="mk">${nt(d.title)}</h1>${d.menu?`<p class="menu">${d.menu.split(' · ').map(x=>`<span>${x}</span>`).join('<i> · </i>')}</p>`:''}<p class="sub">${d.sub}</p>${d.from?`<dl class="goal"><div><dt>The problem</dt><dd>${d.goal[0]}</dd></div><div><dt>The goal</dt><dd>${d.goal[1]}</dd></div></dl><p class="from"><a href="${d.from}.html">See last version, the one I cooked</a></p>`:''}${more(d)}
<p class="facts">${d.draft?`<span><b>Last changed</b> ${nb(d.draft)}</span>`:`<span><b>Times cooked</b> ${d.times}</span><span><b>${d.ver}</b>${d.how?', '+d.how:d.changed?', changed since I cooked it':d.cooked?', '+d.cooked:', as cooked'}</span>`}${d.facts.map(([a,b])=>`<span><b>${a}</b> ${nb(b)}</span>`).join('')}</p>
<div class="act"><button class="go" id="start">Start cooking</button><button type="button" class="how" aria-expanded="false" aria-controls="how">How to use this page</button></div>${how(d)}</div>${d.img?`
<figure><svg class="art" viewBox="${(d.vb||[0,0,d.iw,d.ih]).join(' ')}" role="${d.notes?'group':'img'}" aria-label="Pastel sketch: ${d.alt}"><image href="${d.img}" width="${d.iw}" height="${d.ih}"/>${d.raw||(d.L||[]).map(l=>d.notes?`<g class="tap" role="button" tabindex="0" aria-expanded="false" aria-controls="n${noteFor(d.id,l[0],d.notes)}">${lab(l)}</g>`:lab(l)).join('')}</svg>${notes(d)}${d.from?`<figcaption class="small">This is ${d.after}. The next one gets its own drawing once I’ve cooked it.</figcaption>`:d.draft?`<figcaption class="small">${d.cap||'Drawn from the recipe. I haven’t made it yet.'}</figcaption>`:d.yours?(d.cap?`<figcaption class="small">${d.cap}</figcaption>`:''):`<figcaption class="small">${d.cap||'Drawn from the recipe. No photo of this one yet.'}</figcaption>`}</figure>`:''}</section>
<div class="w cook">${d.warn?`<p class="warn">${nb(d.warn)}</p>`:''}
<section id="ingredients"><div class="ih"><h2>Ingredients</h2><div class="un" role="group" aria-label="Units"><button data-u="g" aria-pressed="true">g, °C</button><button data-u="oz" aria-pressed="false">oz, °F</button></div></div><div class="srv"${d.fixed?' style="display:none"':''}><button id="less" aria-label="Fewer servings">−</button><output id="n">${d.base}</output><button id="more" aria-label="More servings">+</button><span id="unit">${d.unit?d.unit[d.base>1?1:0]:'servings'}</span></div>
<p class="small"${d.fixed?' style="margin-top:10px"':''}>${d.draft?'A plan, not a tested recipe. ':''}${d.fixed?'':`Every amount rescales, in the method too. Times are for ${['','one','two','three','four','five','six'][d.base]}${d.unit?' '+d.unit[d.base>1?1:0]:''}.`}${d.note?(d.fixed?'':' ')+nb(d.note):''}</p><div id="ing"></div></section>
<section id="method"><h2>Method</h2><p class="small" style="margin-top:10px">Tap a time to start a timer.</p><div id="steps"></div></section></div>
<section class="w">${d.from?`<h2 class="new">What’s different from ${d.after}</h2>`:''}<div class="story${d.from?' diff':''}">${d.story.map(([a,b])=>`<div><${d.from?'h3':'h2'}>${a}</${d.from?'h3':'h2'}><p>${nb(b)}</p></div>`).join('')}</div><p class="al"><b>Contains</b> ${d.al}</p></section>
<section id="next-v"><div class="w"><div><h2>${nv}</h2><p class="lead">${d.lead||'Nothing here has been cooked yet. These are the first things I’d check.'}</p>${!d.fixed&&d.next.some(([,b])=>/\d g\b/.test(b))?`<p class="small">These amounts are for ${['','one','two','three','four','five','six'][d.base]} ${d.unit?d.unit[d.base>1?1:0]:d.base>1?'servings':'serving'}. They don’t rescale.</p>`:''}${todo?`<p class="todo"><a class="go" href="${todo.id}.html">Cook the next one</a></p><p class="small">The full recipe with these changes written in, with its own timers and notes. Not cooked yet.</p>`:''}${d.photo?`<figure><img src="photo-${d.id}.jpg" width="${d.photo[0]}" height="${d.photo[1]}" loading="lazy" alt="Photo: ${d.photo[3]||d.alt}"><figcaption>${d.photo[2]}</figcaption></figure>`:''}</div>
<dl>${d.next.map(([a,b])=>`<div><dt>${a}</dt><dd>${nb(b)}</dd></div>`).join('')}</dl></div></section>
</main>${foot}
<div id="tray"></div><p id="say" aria-live="assertive" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"></p>
<dialog id="dlg" aria-label="Cook mode"><div class="in"><div class="bar"><span id="pos"></span><button id="close">Close</button></div><div id="one"></div><div class="bar"><button id="prev">Back</button><button class="go" id="next">Next step</button></div></div></dialog>
<script type="application/json" id="data">${JSON.stringify({base:d.base,unit:d.unit,I:d.I,N:d.N,S:d.S})}</script><script src="${ver('recipe.js')}"></script>
</body></html>`)}

// ---------- homepage ----------
// The search list: title, collection and style, then every ingredient with its other names. Frozen desserts get "frozen dessert" if they have no line of their own.
const IDX=Object.fromEntries([...D,...DRAFTS].map(d=>{const c=C.find(c=>c[2].includes(d.id)||c[3].includes(d.id))[0],s=tags[d.id]||(c==='Frozen'?'frozen dessert gelato sorbet':'');if(!s)throw Error('No search tags: '+d.id);
 const m=mins(d.time),quick=m&&m<=30&&!/plus|waiting|known|h\b/.test(d.time)?' 30 min less quick fast easy':'',i=[...new Set(d.I.flatMap(g=>g.slice(1)).map(([a])=>a.replace(/<[^>]+>/g,'').replace(/\s*\([^)]*\)/g,'').split(',')[0].trim()))].filter(a=>!skip.test(a));
 return[d.id,{t:d.title,s:c+' '+s+quick,i:i.map(a=>{const x=also.filter(([re])=>re.test(a.toLowerCase())).map(z=>z[1]).join(' ');const n=proper.test(a)?a:a[0].toLowerCase()+a.slice(1);return x?[n,x]:[n]})}]}));
const shortcuts=only?[]:tries;
for(const w of shortcuts){const l=w.toLowerCase().replace(' or','').split(' ');if(!Object.values(IDX).some(r=>l.every(x=>JSON.stringify(r).toLowerCase().includes(x))))throw Error('This search shortcut finds nothing: '+w)}
// The tiles at the top filter both lists. The chips under "Not cooked yet" only filter that one.
const W=['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty'],num=n=>{const s=W[n]||String(n);return s[0].toUpperCase()+s.slice(1)};
const card=(id,big)=>{const d=by[id]||DRAFTS.find(x=>x.id===id);return `<a class="dish${big?' big':''}" href="${id}.html"><img class="art" src="${d.img}" width="${d.iw}" height="${d.ih}"${big?'':' loading="lazy"'} alt="Pastel sketch: ${d.alt}"><span class="mk">${nt(d.title)}</span><span class="small">${d.count} ingredients, ${nb(d.time)}</span></a>`};
const GLASS='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>';
write('index.html',head('Leo Lee, recipes',num(D.length)+' dishes I’ve cooked at home, weighed to the gram, with notes on what I’d change next time.','','ny-strip')+`
<body id="top">
<header class="w"><a class="mk" href="#top">Leo Lee</a><nav><a href="recipes.html">All recipes</a><a href="tips.html">Tips</a><a href="#about">About</a><a href="recipes.html#find" class="glass" aria-label="Search">${GLASS}</a></nav></header>
<main class="w">
<h1 style="position:absolute;clip-path:inset(50%)">Leo Lee’s recipes</h1>
<section class="top" aria-label="A few dishes">${card(FRONT[0],1)}<div class="six">${FRONT.slice(1).map(x=>card(x)).join('')}</div></section>
<p class="more"><a class="go" href="recipes.html">All ${D.length} recipes</a></p>
<section class="about" id="about"><h2>About</h2><div><p>I’m Leo. I cook at home, and I weigh everything, down to the salt.</p><p>Everything on this page is something I’ve cooked. What went wrong is written at the bottom of each recipe, along with what I’d change next time.</p><p>I’m ${IG} on Instagram. If you cook something from here, tell me how it went.</p></div></section>
</main>${foot}
<script>{const h=location.hash,q=location.search;if(/[?&]q=/.test(q)||/^#(recipes|drafts|find)$/.test(h))location.replace('recipes.html'+q+h)}</script>
</body></html>`);
// ---------- all recipes: search, collections, and the ones not cooked yet ----------
write('recipes.html',head('All recipes, Leo Lee',`Search ${D.length} dishes I’ve cooked at home by ingredient or style.`,'recipes.html','donburi')+`
<body>
<header class="w"><a class="mk" href="index.html">Leo Lee</a><nav><a href="recipes.html" aria-current="page">All recipes</a><a href="tips.html">Tips</a><a href="index.html#about">About</a><a href="#find" id="go-search" class="glass" aria-label="Search">${GLASS}</a></nav></header>
<main class="w">
<h1 style="position:absolute;clip-path:inset(50%)">All recipes</h1>
<section id="find"><form role="search"><label for="q">Search by ingredient or style</label><div class="sb"><input id="q" type="search" placeholder="squid, miso, Italian" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="search"><button type="button" id="clear" hidden>Clear</button></div></form>
<div class="chips" id="tries" role="group" aria-label="Try a style">${shortcuts.map(x=>`<button type="button" aria-pressed="false">${x}</button>`).join('')}</div><p id="found" role="status"></p></section>
<section id="recipes"><h2 id="h-rec">Collections</h2>
<div class="tiles${C.length>7?' two':''}" style="--n:${C.length>7?Math.ceil((C.length+1)/2):C.length+1}"><button aria-pressed="true" data-c="all"><img class="art" src="${ALL}.webp" loading="lazy" alt=""><span><b>All recipes</b>${D.length} recipes</span></button>${C.map(([n,i,l],k)=>`<button aria-pressed="false" data-c="${k}">${fs.existsSync(path.join(root,i+'.webp'))?`<img class="art" src="${i}.webp" loading="lazy" alt="">`:''}<span><b>${n}</b>${l.length?`${l.length} ${l.length==1?'recipe':'recipes'}`:`${C[k][3].length} not cooked yet`}</span></button>`).join('')}</div>
<div id="shelf" aria-live="polite">${C.flatMap(c=>c[2].map(i=>by[i])).map(d=>card(d.id).replace('<a ',`<a data-in="${C.findIndex(c=>c[2].includes(d.id))}" `)).join('')}</div><p class="none" id="bare" hidden></p></section>
${DRAFTS.length?`<section id="drafts"><div class="dh"><h2>Not cooked yet</h2><p>Recipes I’ve worked out but haven’t made. Every number is still a plan.</p></div>
<div class="chips" id="pc" role="group" aria-label="Choose a collection"><button aria-pressed="true" data-c="all">All recipes</button>${C.map(([n,,,l],k)=>l.length?`<button aria-pressed="false" data-c="${k}">${n}</button>`:'').join('')}</div>
<div class="shelf" id="plans" aria-live="polite">${C.flatMap(c=>c[3].map(i=>DRAFTS.find(d=>d.id===i))).map(d=>(d.img?card(d.id):`<a class="dish" href="${d.id}.html"><span class="mk">${nt(d.title)}</span><span class="small">${d.count} ingredients, ${nb(d.time)}</span></a>`).replace('<a ',`<a data-in="${C.findIndex(c=>c[3].includes(d.id))}" `)).join('')}</div><p class="none" id="none" hidden></p></section>`:''}

</main>${foot}
<script>{const all=q=>[...document.querySelectorAll(q)],names=${JSON.stringify(C.map(c=>c[0]))},press=(q,k)=>all(q).forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===k)),show=(q,k)=>all(q).filter(a=>!(a.hidden=k!=='all'&&a.dataset.in!==k)).length;
const plans=k=>{const n=document.getElementById('none');if(!n)return;press('#pc button',k);const c=show('#plans a',k);n.hidden=!!c;n.textContent=c?'':'Nothing waiting in '+names[k]+'.'};
const pick=k=>{press('.tiles button',k);const c=show('#shelf a',k),b=document.getElementById('bare');document.getElementById('shelf').hidden=!c;b.hidden=!!c;b.textContent=c?'':'Nothing cooked in '+names[k]+' yet. What I’ve planned is below.';plans(k)};
all('.tiles button').forEach(b=>b.onclick=()=>pick(b.dataset.c));all('#pc button').forEach(b=>b.onclick=()=>plans(b.dataset.c));window.pick=pick;pick('all')}</script>
<script type="application/json" id="idx">${JSON.stringify(IDX).replace(/</g,'\\u003c')}</script><script src="${ver('search.js')}"></script>
</body></html>`);
// ---------- kitchen tips ----------
{const T=tips.flatMap(g=>g.slice(1)).map(t=>t.join(' ').toLowerCase());for(const w of tipTries)if(!T.some(t=>w.split(' ').every(x=>t.includes(x))))throw Error('This tips shortcut finds nothing: '+w)}
write('tips.html',head('Kitchen tips, Leo Lee','Small things that save time, or save a dish.','tips.html','donburi')+`
<body class="tipp">
<header class="w"><a class="mk" href="index.html">Leo Lee</a><nav><a href="recipes.html">All recipes</a><a href="tips.html" aria-current="page">Tips</a><a href="index.html#about">About</a></nav></header>
<main class="w"><div class="th"><h1>Kitchen tips</h1><p>Small things that save time, or save a dish.</p></div>
<section id="tfind"><form role="search"><label for="q">Search the tips</label><div class="sb"><input id="q" type="search" placeholder="garlic, too salty, freeze" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="search"><button type="button" id="clear" hidden>Clear</button></div></form>
<div class="chips" id="tries" role="group" aria-label="Try a word">${tipTries.map(x=>`<button type="button" aria-pressed="false">${x}</button>`).join('')}</div><p id="found" role="status"></p></section>
${tips.map(([g,...l])=>`<section class="tg"><h2>${g}</h2><dl>${l.map(([a,b,w=''])=>`<div data-also="${also.filter(x=>x[0].test((a+' '+b).toLowerCase())).map(x=>x[1]).concat(w).filter(Boolean).join(' ')}"><dt>${a}</dt><dd>${nb(b)}</dd></div>`).join('')}</dl></section>`).join('')}
<p class="small credit">${credit}</p>
</main>${foot}
<script src="${ver('tips.js')}"></script>
</body></html>`);

// ---------- the list of pages for search engines ----------
if(!preview){const pages=['','recipes.html','tips.html',...D.map(d=>d.id+'.html'),...DRAFTS.map(d=>d.id+'.html')];
write('sitemap.xml',`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${pages.map(p=>`<url><loc>${SITE+p}</loc></url>`).join('\n')}\n</urlset>\n`);
write('robots.txt',`User-agent: *\nAllow: /\n\nSitemap: ${SITE}sitemap.xml\n`)}
if(preview)for(const f of ['site.css','recipe.js','search.js','tips.js','marker.woff2','hanken.woff2','paper.jpg',...D.filter(d=>d.photo).map(d=>`photo-${d.id}.jpg`),...[...D,...DRAFTS].filter(d=>d.img).map(d=>d.img)])fs.copyFileSync(path.join(root,f),path.join(out,f));
console.log(`${D.length} cooked (${frozen.length} frozen), ${DRAFTS.length} drafts -> ${out}`);
