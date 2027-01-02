{
const R=JSON.parse(document.getElementById("data").textContent),$=i=>document.getElementById(i),all=(s,r=document)=>[...r.querySelectorAll(s)];
let n=R.base,at=0,lock=null,ac;const U=()=>(R.unit||["serving","servings"])[n==1?0:1];
const flat=R.S.flatMap(g=>g.slice(1)),dish=document.querySelector("h1").textContent.replace(/\u00a0/g," "),url=document.querySelector("link[rel=canonical]")?.href||location.href.split(/[?#]/)[0];
const slug=url.split("/").pop().replace(".html",""),ver=all(".facts b").map(b=>b.textContent).find(x=>/^v\d+$/.test(x))||"";
const esc=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[c]);

/* amounts follow the serving count */
const f=x=>{const v=x*n/R.base;return v>=100?Math.round(v):v>=10?+(Math.round(v*2)/2).toFixed(1):+v.toFixed(1)};
/* units: recipes are written in g and °C. oz and °F are worked out from the exact grams, never from a rounded number. */
let imp=false;try{imp=localStorage.getItem("units")=="oz"}catch{}
const oz=x=>{const v=x/28.3495;return v>=2?+v.toFixed(1):+v.toFixed(2)};
const lb=(x,sp)=>{const v=x/28.3495;if(v<15.95)return oz(x)+sp+"oz";const big=v>=80;let p=Math.floor(v/16),o=big?Math.round(v-16*p):+(v-16*p).toFixed(1);if(o>=16){p++;o=0}return p+sp+"lb"+(o?" "+o+sp+"oz":"")};
const degF=c=>{const v=c*1.8+32;return c>=105?Math.round(v/5)*5:Math.round(v)};
const units=s=>!imp?s:s.replace(/([−-]?\d+(?:\.\d+)?)(?:(\u2060?–\u2060?)(\d+(?:\.\d+)?))?([ \u00a0])°C/g,(_,a,j,b,sp)=>{const t=degF(+a.replace("−","-"));return String(t).replace("-","−")+(b?j+degF(+b):"")+sp+"°F"})
.replace(/(\d+(?:\.\d+)?)(?:(\u2060?–\u2060?| and )(\d+(?:\.\d+)?))?([ \u00a0])g\b/g,(m,a,j,b,sp)=>+(b||a)<1?m:b&&+b/28.3495<15.95?oz(+a)+j+oz(+b)+sp+"oz":b?lb(+a,sp)+j.replace("–"," to ").replace(/\u2060/g,"")+lb(+b,sp):lb(+a,sp));
const fill=s=>units(s.replace(/\{([\d.]+)\}(?=(?:–\{[\d.]+\})? g\b)/g,(_,x)=>imp?+(x*n/R.base).toFixed(3):f(+x)).replace(/\{([\d.]+)\}/g,(_,x)=>f(+x))).replace(/(\d)–(\d)/g,"$1\u2060–\u2060$2").replace(/(\d) (?=(g|oz|lb|min|s|h|cm|mm)\b|°[CF])/g,"$1\u00a0").replace(/\*(.+?)\*/g,"<b>$1</b>").replace(/\[(\d+)\|(.+?)\]([.,]?)/g,'<span class="nw"><button class="t" data-s="$1" data-l="$2" aria-label="Start a timer: $2">$2</button>$3</span>');
const list=s=>`<ul>${s.slice(1).map(b=>`<li>${fill(b)}</li>`).join("")}</ul>`;

/* notes: kept in this browser only, until they are sent */
const KEY="notes:"+slug;
let notes={s:{},t:{}};
try{const o=JSON.parse(localStorage.getItem(KEY));if(o)notes={...o,s:o.s||{},t:o.t||{}}}catch{}
const save=()=>{const now=new Date().toISOString();notes.d??=now;notes.e=now;notes.q=n;try{localStorage.setItem(KEY,JSON.stringify(notes))}catch{}};
/* d is the first note, e is the last one */
const nice=x=>new Date(x||Date.now()).toLocaleDateString("en-GB",{day:"numeric",month:"long",year:"numeric"}),last=()=>notes.e||notes.d,draft=document.body.classList.contains("draft");
const has=()=>[...Object.values(notes.s),...Object.values(notes.t)].some(v=>v.trim());
const keepN=()=>{if(has()){notes.q=n;try{localStorage.setItem(KEY,JSON.stringify(notes))}catch{}}};
if(has()&&notes.q>=1&&notes.q<=12)n=Math.round(notes.q);
/* the page of a next cook: the file says which version it follows */
const after=document.body.dataset.after,todo="todo" in document.body.dataset;
const goal=[...document.querySelectorAll(".goal dd")].map(e=>e.textContent);
const F=[["taste","How it tasted",(goal.length?"Did it reach the goal? Then: too little":"Too little")+", just right or too much: salt, acid, fat, sweet, bitter, savory, texture, fresh finish"],["wrong","What went wrong","Or any step that wasn’t clear"],["next","What to change next time",""]];

/* Purpose, Tips and Note under each step title. Lines live in "N" in the page data: {"1":["purpose","tip"]} */
const W=R.N||{},open={},wrote={};
const noteName=k=>notes.s[flat[k][0]]?.trim()?"Your note":"Add a note";
const extras=k=>{const w=W[k+1]||[],o=open[k];return `<div class="pt" data-p="${k}"><div class="lk">${["Purpose","Tips"].map((l,i)=>w[i]?`<button data-o="${i}" aria-expanded="${o===i}">${l}</button>`:"").join("")}<button data-o="note" aria-expanded="${!!wrote[k]}">${noteName(k)}</button></div>${o!=null?`<p class="slip">${fill(w[o])}</p>`:""}${wrote[k]?`<textarea data-note="${k}" rows="3" aria-label="Note for step ${k+1}, ${esc(flat[k][0])}" placeholder="What you did, what wasn’t clear, or what you’d change">${esc(notes.s[flat[k][0]]||"")}</textarea>`:""}</div>`};
const anyOpen=()=>Object.values(open).some(v=>v!=null)||Object.values(wrote).some(Boolean);
const sync=()=>{const o=anyOpen();all(".all").forEach(b=>b.hidden=!o);row.classList.toggle("stick",o)};
const redo=k=>{all(`.pt[data-p="${k}"]`).forEach(e=>e.outerHTML=extras(k));sync()};
const collapse=()=>{const box=e=>e.getBoundingClientRect(),top=box(row).bottom,li=all("#steps [data-k]"),keep=li.find(e=>box(e).top>=top-8&&box(e).top<innerHeight-80)||li.find(e=>box(e).bottom>top),y=keep&&Math.max(box(keep).top,top);
for(const o of[open,wrote])for(const k in o)delete o[k];all(".pt").forEach(e=>e.outerHTML=extras(+e.dataset.p));sync();
if(keep&&top>0&&!$("dlg").open)scrollBy({top:box(keep).top-y,behavior:"instant"})};

/* tasting notes and export */
const tasting=()=>`<h2>Tasting notes</h2><p class="small">Write while you eat. Send or download gives you the whole recipe with your notes in it. Until then, they’re only in this browser.</p>${F.map(([i,l,h])=>`<label>${l}<textarea data-f="${i}" rows="3" placeholder="${h}">${esc(notes.t[i]||"")}</textarea></label>`).join("")}${draft||todo?"":`<label class="ck"><input type="checkbox" data-n${notes.n?" checked":""}>I made the changes under Next cook</label>`}<div class="out"><button class="go" data-x="send">${navigator.share?"Send notes":"Email notes"}</button><button data-x="file">Download .md</button><button data-x="copy">Copy notes</button><button data-x="clear">Clear</button></div><p class="small say" role="status"></p><p class="small">Want to tell me how it went? Tap Copy notes, then message <a href="https://www.instagram.com/ymlee616/">@ymlee616</a> on Instagram.</p>`;
/* notes on their own, short enough to paste into a message */
const info=()=>{const a=nice(notes.d),z=nice(last()),day=a==z?z:`first note ${a}, last note ${z}`;return `- Date: ${day}\n- ${R.unit?`Makes: ${n} ${U()}`:`Servings: ${n}`}\n- Recipe: ${ver?`the ${ver} page, ${todo?"":notes.n?"with the Next cook changes, ":"Next cook changes not ticked, "}`:after?`the next cook after ${after}, not cooked before, `:draft?"a draft, not cooked before, ":""}${url}\n- Units on the page: ${imp?"oz and °F":"g and °C"}\n${goal.length?`- The problem last time: ${goal[0]}\n- The goal this time: ${goal[1]}\n`:""}`};
const oldNotes=()=>Object.keys(notes.s).filter(k=>!flat.some(s=>s[0]==k)&&notes.s[k].trim()).map(k=>`### ${k}\n\n${notes.s[k].trim()}\n`);
const tasted=()=>{const t=F.filter(([i])=>notes.t[i]?.trim()).map(([i,l])=>`### ${l}\n\n${notes.t[i].trim()}\n`);return t.length?["## Tasting\n",...t]:[]};
const notesOnly=()=>{const steps=flat.map((s,i)=>notes.s[s[0]]?.trim()?`### ${i+1}. ${s[0]}\n\n${notes.s[s[0]].trim()}\n`:"").filter(Boolean),old=oldNotes();
return [`# ${dish}: cooking notes\n`,info(),...(steps.length+old.length?["## Steps\n",...steps,...old]:[]),...tasted()].join("\n")};
/* the whole recipe, in the servings and units on the page, with every note under its step */
const md=h=>plain(h.replace(/<\/?b>/g,"**")),quote=v=>"> **My note:** "+v.trim().replace(/[ \t]*\n\s*/g,"  \n> ")+"\n";
const markdown=()=>{let k=0;const warn=document.querySelector(".warn"),al=document.querySelector(".al"),old=oldNotes(),next=notes.n?all("#next-v dl>div").map(d=>`- **${plain(d.querySelector("dt").innerHTML)}** ${plain(d.querySelector("dd").innerHTML)}`):[];
return [`# ${dish}: recipe and cooking notes\n`,info(),"Lines marked “My note” were written while cooking. The rest is the recipe from the page.\n",warn?md(warn.innerHTML)+"\n":"",
"## Ingredients\n",...R.I.map(g=>(g[0]?`### ${plain(fill(g[0]))}\n\n`:"")+g.slice(1).map(r=>"- "+plain(fill(r[0]))+(r[1]?": "+plain(fill(r[1])):"")).join("\n")+"\n"),
"## Method\n",...R.S.flatMap(g=>[g[0]?`### ${plain(g[0])}\n`:"",...g.slice(1).map(s=>{const t=notes.s[s[0]]?.trim();return `${g[0]?"####":"###"} ${++k}. ${plain(units(s[0]))}\n\n${s.slice(1).map(b=>"- "+md(fill(b))).join("\n")}\n${t?"\n"+quote(t):""}`})]),
al?md(al.innerHTML)+"\n":"",...(next.length?[`## Next cook changes, ticked as made\n`,`Not in the recipe above. Any amounts here are for ${R.base} ${R.unit?R.unit[R.base==1?0:1]:R.base==1?"serving":"servings"}.\n`,next.join("\n")+"\n"]:[]),
...(old.length?["## Notes on steps that have changed since\n",...old]:[]),...tasted()].filter(Boolean).join("\n")};
const fileName=()=>{const d=new Date(last()||Date.now()),p=x=>String(x).padStart(2,0);return `${slug}-notes-${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}.md`};
const download=()=>{const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([markdown()],{type:"text/markdown"}));a.download=fileName();a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5e3)};
const email=()=>{const m=(b)=>`mailto:?subject=${encodeURIComponent("Cooking notes: "+dish)}&body=${encodeURIComponent(b)}`;download();let u=m(notesOnly()+`\nThe whole recipe with these notes is in the attached file, ${fileName()}.`);if(u.length>1900)u=m(`The recipe for ${dish} with my notes is in the attached file, ${fileName()}.\n\nRecipe: ${url}`);location.href=u;return `Saved as ${fileName()}, with the whole recipe. Attach it to the email.`};
const act={async send(){const file=new File([markdown()],fileName(),{type:"text/markdown"}),title="Recipe and notes: "+dish;
if(navigator.share)try{await navigator.share(navigator.canShare?.({files:[file]})?{files:[file],title}:{title,text:markdown()});return "Sent to the app you picked."}catch(e){if(e.name=="AbortError")return ""}return email()},
file(){download();return `Saved as ${fileName()}.`},async copy(){try{await navigator.clipboard.writeText(notesOnly());return "Your notes are copied."}catch{return "Copying is blocked here. Use Download."}}};
let sure=0;
const wipe=b=>{if(!sure){sure=1;b.textContent="Tap again to clear";setTimeout(()=>{sure=0;b.textContent="Clear"},4e3);return ""}sure=0;notes={s:{},t:{}};try{localStorage.removeItem(KEY)}catch{}all("[data-f],[data-note]").forEach(e=>e.value="");all("[data-n]").forEach(e=>e.checked=false);$("old")?.remove();all('[data-o="note"]').forEach(e=>e.textContent="Add a note");b.textContent="Clear";return "Cleared."};

document.addEventListener("input",e=>{if("n" in e.target.dataset){notes.n=e.target.checked;all("[data-n]").forEach(o=>o.checked=notes.n);return save()}const {note,f:field}=e.target.dataset;if(note==null&&!field)return;const v=e.target.value;
if(field)notes.t[field]=v;else{notes.s[flat[note][0]]=v;all(`.pt[data-p="${note}"] [data-o="note"]`).forEach(b=>b.textContent=noteName(note))}
all(field?`[data-f="${field}"]`:`[data-note="${note}"]`).forEach(o=>{if(o!==e.target)o.value=v});save()});
document.addEventListener("click",async e=>{const b=e.target.closest("[data-o],[data-x],.all");if(!b)return;
if(b.matches(".all"))return collapse();
if(b.dataset.x){const s=b.closest(".taste,#one").querySelector(".say");s.textContent=b.dataset.x=="clear"?wipe(b):has()?await act[b.dataset.x]():"Nothing written yet.";return}
const k=+b.closest(".pt").dataset.p,o=b.dataset.o,root=b.closest("#one")||$("steps");
if(o=="note")wrote[k]=!wrote[k];else open[k]=open[k]===+o?null:+o;redo(k);
const p=root.querySelector(`.pt[data-p="${k}"]`);(o=="note"&&wrote[k]?p.querySelector("textarea"):p.querySelector(`[data-o="${o}"]`)).focus({preventScroll:o!="note"})});

/* the whole recipe as plain text, with the servings and units on the page */
const plain=h=>{const e=document.createElement("div");e.innerHTML=h;return e.textContent.replace(/\u2060/g,"").replace(/\u00a0/g," ").trim()};
const recipeText=()=>{let k=0;const warn=document.querySelector(".warn"),al=document.querySelector(".al");return [dish,draft?"Not cooked yet. Every number is a plan.":"",R.unit?`Makes ${n} ${U()}`:`Serves ${n}`,"From "+url,"",warn?plain(warn.innerHTML)+"\n":"","INGREDIENTS","",...R.I.map(g=>plain(fill(g[0]))+"\n"+g.slice(1).map(r=>"- "+plain(fill(r[0]))+(r[1]?": "+plain(fill(r[1])):"")).join("\n")+"\n"),"METHOD","",...R.S.map(g=>(g[0]?g[0]+"\n\n":"")+g.slice(1).map(s=>`${++k}. ${plain(units(s[0]))}\n`+s.slice(1).map(b=>"- "+plain(fill(b))).join("\n")).join("\n\n")+"\n"),al?plain(al.innerHTML):""].filter((x,i,a)=>x||a[i-1]).join("\n")};
$("copy-recipe").onclick=async()=>{const s=$("how").querySelector(".say");try{await navigator.clipboard.writeText(recipeText());s.textContent="Copied. Now paste it."}catch{s.textContent="Copying is blocked here. Select the text on the page instead."}};

/* page */
$("ing").innerHTML=R.I.map((g,a)=>`<div class="grp"><h3 data-t="${g[0].replace(/"/g,"&quot;")}"></h3>${g.slice(1).map((r,b)=>`<label><input type="checkbox" id="i${a}-${b}"><span data-t="${r[0].replace(/"/g,"&quot;")}"></span><b data-t="${r[1]}"></b></label>`).join("")}</div>`).join("");
const row=document.createElement("div"),hint=$("method").querySelector(".small"),allBtn='<button class="all" hidden>Collapse all</button>';
row.className="mrow";hint.replaceWith(row);row.append(hint);row.insertAdjacentHTML("beforeend",allBtn);
$("steps").insertAdjacentHTML("afterend",`<div class="taste" id="tasting">${tasting()}</div>`);
$("close").insertAdjacentHTML("beforebegin",allBtn);
/* notes left over from another day would end up in this cook's file */
if(has()&&nice(last())!=nice())row.insertAdjacentHTML("beforebegin",`<p class="small" id="old">Your notes from ${nice(last())} are still here. Cooking it again? Send them, then tap Clear at the bottom.</p>`);
/* text that doesn't come from the page data, such as the safety line and the notes, converts too */
const still=all(".warn,.facts,.sub,.story,#next-v dl,#next-v .lead,#ingredients>.small").map(e=>[e,e.innerHTML.replace(/&nbsp;/g,"\u00a0")]),pick=all("[data-u]");
pick.forEach(b=>b.onclick=()=>{imp=b.dataset.u=="oz";try{localStorage.setItem("units",b.dataset.u)}catch{}draw()});
const draw=()=>{still.forEach(([e,h])=>e.innerHTML=units(h));pick.forEach(b=>b.setAttribute("aria-pressed",String((b.dataset.u=="oz")==imp)));$("n").value=n;$("unit").textContent=U();$("less").disabled=n<2;$("more").disabled=n>11;let k=0;
all("[data-t]").forEach(e=>e.innerHTML=fill(e.dataset.t));
$("steps").innerHTML=R.S.map(g=>`${g[0]?`<h3>${g[0]}</h3>`:""}<ol>${g.slice(1).map(s=>`<li data-k="${k}"><span class="no">${k+1}</span><div><h4>${units(s[0])}</h4>${extras(k++)}${list(s)}</div></li>`).join("")}</ol>`).join("");tick()};
$("less").onclick=()=>{if(n>1){n--;keepN();draw()}};$("more").onclick=()=>{if(n<12){n++;keepN();draw()}};

/* cook mode: every step, then the tasting notes */
const show=()=>{const s=flat[at],o=$("one");$("pos").textContent=s?`Step ${at+1} of ${flat.length}, for ${n}${R.unit?" "+U():""}`:"Last thing";o.dataset.k=at;o.classList.toggle("taste",!s);o.innerHTML=s?`<h2>${units(s[0])}</h2>${extras(at)}${list(s)}`:tasting();o.scrollTop=0;$("prev").disabled=!at;$("next").textContent=!s?"Done":at==flat.length-1?"Taste it":"Next step";sync();tick()};
const go=d=>{if(at+d>flat.length){at=0;$("dlg").close();return}at=Math.max(0,at+d);show()};
$("start").onclick=async()=>{show();$("dlg").showModal();$("one").after($("tray"));$("dlg").append($("say"));$("next").focus();try{lock=await navigator.wakeLock.request("screen")}catch{}};
$("close").onclick=()=>$("dlg").close();$("prev").onclick=()=>go(-1);$("next").onclick=()=>go(1);
$("dlg").addEventListener("close",()=>{document.body.append($("tray"),$("say"));lock?.release().catch(()=>{});lock=null;all("#steps .pt").forEach(e=>e.outerHTML=extras(+e.dataset.p));sync()});
$("dlg").addEventListener("keydown",e=>{if(e.target.matches("textarea"))return;if(e.key=="ArrowRight")go(1);if(e.key=="ArrowLeft")go(-1)});

/* timers: the tapped time turns into the countdown, and a card shows it wherever you are */
const T=[],title=document.title,clock=s=>{const h=s/3600|0,m=(s%3600)/60|0;return(h?h+":"+String(m).padStart(2,0):m)+":"+String(s%60).padStart(2,0)};
const beep=()=>{try{navigator.vibrate?.([300,150,300]);[0,.3,.6].forEach(d=>{const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=880;g.gain.value=.25;o.connect(g).connect(ac.destination);o.start(ac.currentTime+d);o.stop(ac.currentTime+d+.16)})}catch{}};
const stop=t=>{t.el.remove();T.splice(T.indexOf(t),1);tick()};
document.addEventListener("click",e=>{const b=e.target.closest(".t");if(!b)return;try{ac??=new AudioContext();ac.resume()}catch{}
const box=b.closest("[data-k]"),k=+box.dataset.k,id=k+"-"+all(".t",box).indexOf(b),on=T.find(t=>t.id==id);
if(on){if(on.ok)stop(on);else on.el.animate?.([{transform:"scale(1)"},{transform:"scale(1.04)"},{transform:"scale(1)"}],300);return}
const el=document.createElement("div"),len=b.dataset.s*1000,range=b.dataset.l.includes("–");el.className="run";
el.innerHTML=`<b></b><span>Step ${k+1}, ${flat[k][0]}<br>${range?"First check of ":""}${b.dataset.l}</span><button>Stop</button><i></i>`;
const t={id,k,len,range,end:Date.now()+len,el,rings:0};el.querySelector("button").onclick=()=>stop(t);T.push(t);$("tray").append(el);tick()});
function tick(){const now=Date.now();
T.forEach(t=>{const ms=Math.max(0,t.end-now),s=Math.ceil(ms/1000);t.txt=s?clock(s):t.range?"Check it":"Done";t.el.querySelector("b").textContent=t.txt;t.el.style.setProperty("--p",1-ms/t.len);
if(!s&&!t.ok){t.ok=1;t.el.classList.add("done");t.el.querySelector("button").textContent="Clear";$("say").textContent=`Step ${t.k+1}, ${flat[t.k][0]}: timer done`}
if(t.ok&&t.rings<3&&now>=t.end+t.rings*4000){t.rings++;beep()}});
all("[data-k]").forEach(box=>all(".t",box).forEach((b,i)=>{const t=T.find(t=>t.id==box.dataset.k+"-"+i),x=t?t.txt:b.dataset.l;b.classList.toggle("on",!!t);b.classList.toggle("ok",!!t?.ok);if(b.textContent!=x)b.textContent=x}));
const first=T.filter(t=>!t.ok).sort((a,b)=>a.end-b.end)[0],w=T.some(t=>t.ok)?"Timer done, ":first?first.txt+", ":"";if(document.title!=w+title)document.title=w+title}
setInterval(tick,250);draw();sync();
}
/* Inspiration, and a note behind every name in the sketch. The title and the sketch are centered next to each other, so hold both still while a card opens */
{const $=i=>document.getElementById(i),all=(s,r=document)=>[...r.querySelectorAll(s)],h=document.querySelector(".hero"),K=h?[...h.children]:[],hold=()=>{if(innerWidth<=760||K[0].style.alignSelf)return;const t=h.getBoundingClientRect().top+parseFloat(getComputedStyle(h).paddingTop);K.map(k=>[k,k.getBoundingClientRect().top-t]).forEach(([k,y])=>{k.style.alignSelf="start";k.style.marginTop=y+"px"})};
const group=(sel,after)=>{const B=all(sel);for(const b of B){const go=()=>{hold();const on=b.getAttribute("aria-expanded")!=="true",id=b.getAttribute("aria-controls");for(const x of B){const c=x.getAttribute("aria-controls"),y=on&&c===id;x.setAttribute("aria-expanded",y);$(c).hidden=!y}after?.(on)};b.addEventListener("click",go);if(b.matches("g"))b.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();go()}})}};
group(".more button");group(".how");
const T=document.querySelector(".bite");if(T){const a=T.querySelector(".also"),hint=T.querySelector("p");group(".tap,.also button",on=>{if(a)a.hidden=!on;hint.hidden=on;if(on)T.scrollIntoView({block:"nearest",behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"})});
/* A green line under each name, and a big enough place to tap on a phone. Tapping the food its arrow points at works too */
const svg=document.querySelector("svg.art"),mark=()=>{const u=svg.viewBox.baseVal.width/svg.getBoundingClientRect().width;for(const g of all(".tap",svg)){all("rect,line,circle",g).forEach(e=>e.remove());const t=g.querySelector("text"),b=t.getBBox(),y=+t.getAttribute("y"),H=Math.max(44*u,b.height),W=Math.max(44*u,b.width+16),mk=(n,o)=>{const e=document.createElementNS("http://www.w3.org/2000/svg",n);for(const k in o)e.setAttribute(k,o[k]);e.setAttribute("transform",t.getAttribute("transform"));return e};const q=g.querySelector("path").getAttribute("d").match(/Q\S+ \S+ (\S+) (\S+?)M/),c=mk("circle",{cx:q[1],cy:q[2],r:80});c.removeAttribute("transform");g.prepend(c);g.prepend(mk("rect",{x:b.x+b.width/2-W/2,y:y-30-H/2,width:W,height:H,rx:12}));t.after(mk("line",{x1:b.x+4,x2:b.x+b.width-4,y1:y+20,y2:y+20}))}};document.fonts.ready.then(mark);addEventListener("load",mark);addEventListener("resize",mark)}
addEventListener("resize",()=>K.forEach(k=>k.style.alignSelf=k.style.marginTop=""))}
