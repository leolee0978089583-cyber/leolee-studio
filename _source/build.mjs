// Builds leolee.studio. From the repository's main folder:  node _source/build.mjs
// Writes the pages there. To look first:  node _source/build.mjs --preview <folder>
import fs from 'fs';import path from 'path';import {createHash} from 'crypto';import {fileURLToPath} from 'url';
import {recipes} from './recipes/recipes.mjs';
import {drafts} from './drafts/drafts.mjs';
import {recipes as frozen} from './frozen/recipes.mjs';
import {drafts as frozenDrafts} from './frozen/drafts.mjs';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.join(here,'..');
const pv=process.argv.indexOf('--preview'),preview=pv>0,out=preview?path.resolve(process.argv[pv+1]):root;
fs.mkdirSync(out,{recursive:true});
const D=[...recipes,...frozen],DRAFTS=[...drafts,...frozenDrafts.map(d=>({...d,kind:'Frozen'}))].sort((a,b)=>new Date(b.draft)-new Date(a.draft)||a.title.localeCompare(b.title));

// The collections on the homepage: name, the dish whose picture stands for it, and the dishes in it.
const C=[['Appetizers','pizzetta',['pizzetta','squash-salad','octopus']],['Beef','ny-strip',['ny-strip','beurre-blanc','tartare','donburi']],['Seafood','bonito-crudo',['bonito-crudo','seafood-pasta','miso-black-cod']],['Chicken','golden-soup',['golden-soup','fried-chicken']],['Drinks','matcha-latte',['matcha-latte','sicilian-coffee']],['Sweets','creme-brulee',['creme-brulee','rice-pudding']]];
if(frozen.length)C.push(['Frozen',frozen[0].id,frozen.map(d=>d.id)]);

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
for(const c of C)for(const i of c[2])if(!ids.includes(i))throw Error('Unknown dish in '+c[0]+': '+i);

const by=Object.fromEntries(D.map(d=>[d.id,d]));
const nb=s=>s.replace(/(\d)–(\d)/g,'$1\u2060–\u2060$2').replace(/(\d) (?=(g|min|s|h|cm|mm)\b|°C)/g,'$1\u00a0');
const nt=t=>t.split(' ').length<4?t:t.replace(/ (\S+)$/,'\u00a0$1');
// A label: text, x, y, tilt, arrow start x y, arrow tip x y. Optional: 'end' when x is the right edge of the word, and [x,y] to bend the arrow yourself.
const lab=([t,x,y,r,x1,y1,x2,y2,end,q])=>{const a=Math.atan2(y2-y1,x2-x1),L=Math.hypot(x2-x1,y2-y1),[mx,my]=q||[(x1+x2)/2-Math.sin(a)*L*.16,(y1+y2)/2+Math.cos(a)*L*.16],b=Math.atan2(y2-my,x2-mx),p=(d)=>`${(x2-30*Math.cos(b+d)).toFixed(0)} ${(y2-30*Math.sin(b+d)).toFixed(0)}`;return `<text x="${x}" y="${y}"${end?' text-anchor="end"':''} transform="rotate(${r} ${x} ${y})">${t}</text><path d="M${x1} ${y1}Q${mx.toFixed(0)} ${my.toFixed(0)} ${x2} ${y2}M${p(.55)}L${x2} ${y2}L${p(-.55)}"/>`};
const att=s=>s.replace(/<[^>]+>/g,'').replace(/&/g,'&amp;').replace(/"/g,'&quot;');
const SITE='https://leolee.studio/';
// A new ?v= whenever the file changes, so browsers never mix an old script with a new page.
const ver=f=>f+'?v='+createHash('md5').update(fs.readFileSync(path.join(root,f))).digest('hex').slice(0,8);
const head=(title,desc,page,og)=>`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${title}</title>
${preview?'':`<meta name="description" content="${att(desc)}"><link rel="canonical" href="${SITE+page}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><meta property="og:title" content="${title}"><meta property="og:description" content="${att(desc)}">${og?`<meta property="og:image" content="${SITE}og-${og}.jpg">`:''}<meta property="og:url" content="${SITE+page}"><meta property="og:type" content="website"><meta name="twitter:card" content="${og?'summary_large_image':'summary'}">
`}<link rel="stylesheet" href="${ver('site.css')}"></head>`;
const foot=`<footer><div class="w"><a class="mk" href="index.html">Leo Lee</a><span>g and °C, or switch to oz and °F. leolee.studio</span></div></footer>`;
const write=(f,t)=>fs.writeFileSync(path.join(out,f),t);

// ---------- recipe pages: one layout for cooked dishes and drafts ----------
for(const d of [...D,...DRAFTS]){const nv=d.draft?'v1':'v'+(+d.ver[1]+1),og=!d.draft||fs.existsSync(path.join(root,`og-${d.id}.jpg`))?d.id:'';
write(d.id+'.html',head(d.title+(d.draft?' (not cooked yet)':'')+', Leo Lee',d.sub,d.id+'.html',og)+`
<body class="rec${d.draft?' draft':''}">
<header class="w"><a class="mk" href="index.html">Leo Lee</a><nav><a href="index.html#${d.draft?'drafts">All drafts':'recipes">All recipes'}</a><a href="#ingredients">Ingredients</a><a href="#method">Method</a><a href="#next-v">${nv} notes</a></nav></header>
<main>
<section class="hero w${d.img?'':' plain'}"><div>${d.draft?'<p class="tag">Not cooked yet</p>':''}<h1 class="mk">${nt(d.title)}</h1><p class="sub">${d.sub}</p>
<p class="facts">${d.draft?`<span><b>Last changed</b> ${nb(d.draft)}</span>`:`<span><b>Times cooked</b> ${d.times}</span><span><b>${d.ver}</b>${d.cooked?', '+d.cooked:', as cooked'}</span>`}${d.facts.map(([a,b])=>`<span><b>${a}</b> ${nb(b)}</span>`).join('')}</p>
<button class="go" id="start">Start cooking</button></div>${d.img?`
<figure><svg class="art" viewBox="${(d.vb||[0,0,d.iw,d.ih]).join(' ')}" role="img" aria-label="Pastel sketch: ${d.alt}"><image href="${d.img}" width="${d.iw}" height="${d.ih}"/>${d.raw||(d.L||[]).map(lab).join('')}</svg>${d.draft?`<figcaption class="small">${d.cap||'Drawn from the recipe. I haven’t made it yet.'}</figcaption>`:d.yours?(d.cap?`<figcaption class="small">${d.cap}</figcaption>`:''):`<figcaption class="small">Drawn from the recipe. No photo of this one yet.</figcaption>`}</figure>`:''}</section>
<div class="w cook">${d.warn?`<p class="warn">${nb(d.warn)}</p>`:''}
<section id="ingredients"><div class="ih"><h2>Ingredients</h2><div class="un" role="group" aria-label="Units"><button data-u="g" aria-pressed="true">g, °C</button><button data-u="oz" aria-pressed="false">oz, °F</button></div></div><div class="srv"${d.fixed?' style="display:none"':''}><button id="less" aria-label="Fewer servings">−</button><output id="n">${d.base}</output><button id="more" aria-label="More servings">+</button><span id="unit">${d.unit?d.unit[d.base>1?1:0]:'servings'}</span></div>
<p class="small"${d.fixed?' style="margin-top:10px"':''}>${d.draft?'A plan, not a tested recipe. ':''}${d.fixed?'':`Every amount rescales, in the method too. Times are for ${['','one','two','three','four','five','six'][d.base]}${d.unit?' '+d.unit[d.base>1?1:0]:''}.`}${d.note?(d.fixed?'':' ')+nb(d.note):''}</p><div id="ing"></div></section>
<section id="method"><h2>Method</h2><p class="small" style="margin-top:10px">Tap a time to start a timer.</p><div id="steps"></div></section></div>
<section class="w"><div class="story">${d.story.map(([a,b])=>`<div><h2>${a}</h2><p>${nb(b)}</p></div>`).join('')}</div></section>
<section id="next-v"><div class="w"><div><h2>${d.draft?'What to watch in v1':`Comments for ${nv}`}</h2><p class="lead">${d.lead||'Nothing here has been cooked yet. These are the first things I’d check.'}</p>${d.photo?`<figure><img src="strip.jpg" width="1512" height="1400" alt="Photo of v1 on the plate"><figcaption>v1 on the plate</figcaption></figure>`:''}</div>
<dl>${d.next.map(([a,b])=>`<div><dt>${a}</dt><dd>${nb(b)}</dd></div>`).join('')}</dl></div></section>
</main>${foot}
<div id="tray"></div><p id="say" aria-live="assertive" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"></p>
<dialog id="dlg" aria-label="Cook mode"><div class="in"><div class="bar"><span id="pos"></span><button id="close">Close</button></div><div id="one"></div><div class="bar"><button id="prev">Back</button><button class="go" id="next">Next step</button></div></div></dialog>
<script type="application/json" id="data">${JSON.stringify({base:d.base,unit:d.unit,I:d.I,N:d.N,S:d.S})}</script><script src="${ver('recipe.js')}"></script>
</body></html>`)}

// ---------- homepage ----------
const W=['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty'],num=n=>{const s=W[n]||String(n);return s[0].toUpperCase()+s.slice(1)};
const card=(id,big)=>{const d=by[id]||DRAFTS.find(x=>x.id===id);return `<a class="dish${big?' big':''}" href="${id}.html"><img class="art" src="${d.img}" width="${d.iw}" height="${d.ih}" alt="Pastel sketch: ${d.alt}"><span class="mk">${nt(d.title)}</span><span class="small">${d.count} ingredients, ${nb(d.time)}</span></a>`};
write('index.html',head('Leo Lee, recipes',num(D.length)+' dishes I’ve cooked at home, weighed to the gram, with notes on what I’d change next time.','','ny-strip')+`
<body>
<header class="w"><a class="mk" href="#top" id="top">Leo Lee</a><nav><a href="#recipes">Recipes</a>${DRAFTS.length?'<a href="#drafts">Not cooked yet</a>':''}<a href="#about">About</a></nav></header>
<main class="w">
<h1 style="position:absolute;clip-path:inset(50%)">Leo Lee’s recipes</h1>
<section class="top" aria-label="Recent dishes">${card('ny-strip',1)}<div class="four">${['bonito-crudo','seafood-pasta','tartare','octopus'].map(x=>card(x)).join('')}</div></section>
<section id="recipes"><h2>Collections</h2>
<div class="tiles" style="--n:${C.length}">${C.map(([n,i,l],k)=>`<button aria-pressed="${!k}" data-c="${k}"><img class="art" src="${i}.webp" alt=""><span><b>${n}</b>${l.length} ${l.length>1?'recipes':'recipe'}</span></button>`).join('')}</div>
<div id="shelf" aria-live="polite">${D.map(d=>card(d.id).replace('<a ',`<a data-in="${C.map((c,k)=>c[2].includes(d.id)?k:'').join('')}" `)).join('')}</div></section>
${DRAFTS.length?`<section id="drafts"><div class="dh"><h2>Not cooked yet</h2><p>Recipes I’ve worked out but haven’t made. Every number is still a plan.</p></div>
${DRAFTS.every(d=>d.img)?`<div class="shelf">${DRAFTS.map(d=>card(d.id)).join('')}</div>`:`<ul class="dl">${DRAFTS.map(d=>`<li><a href="${d.id}.html"><span class="mk">${d.title}</span><span>${nb(d.sub.replace(/<[^>]+>/g,'').split(/(?<=\.) /)[0])}</span><span class="small">${d.kind?d.kind+'. ':''}Last changed ${nb(d.draft)}</span></a></li>`).join('')}</ul>`}</section>`:''}
<section class="about" id="about"><h2>About</h2><div><p>I’m Leo. I cook at home, and I weigh everything, down to the salt.</p><p>${DRAFTS.length?'Everything in the collections is something I’ve cooked. What went wrong is written at the bottom of each page, along with what I’d change next time. What I haven’t made yet has its own list.':'A recipe only goes up here once I’ve cooked it. What went wrong is written at the bottom of each page, along with what I’d change next time.'}</p></div></section>
</main>${foot}
<script>{const B=[...document.querySelectorAll('.tiles button')],pick=k=>{B.forEach(b=>b.setAttribute('aria-pressed',b.dataset.c==k));document.querySelectorAll('#shelf a').forEach(a=>a.style.display=a.dataset.in.includes(k)?'':'none')};B.forEach(b=>b.onclick=()=>pick(b.dataset.c));pick('0')}</script>
</body></html>`);
if(preview)for(const f of ['site.css','recipe.js','marker.woff2','hanken.woff2','paper.jpg','strip.jpg',...[...D,...DRAFTS].filter(d=>d.img).map(d=>d.img)])fs.copyFileSync(path.join(root,f),path.join(out,f));
console.log(`${D.length} cooked (${frozen.length} frozen), ${DRAFTS.length} drafts -> ${out}`);
