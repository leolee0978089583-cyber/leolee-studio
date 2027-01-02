/* Search on the All recipes page: title, collection, ingredients and style. Every word has to be in the recipe. A word nobody uses yet, like "mis", matches the start of one. */
{const box=document.getElementById("q"),idx=JSON.parse(document.getElementById("idx").textContent),$=i=>document.getElementById(i),all=q=>[...document.querySelectorAll(q)];
const low=s=>s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[’']/g,""),split=s=>low(s).match(/[a-z0-9]+|\p{L}+/gu)||[];
const skip=new Set("with and the a an in of for or recipe recipes dish dishes food style".split(" "));
const stem=w=>!/^[a-z]{4,}$/.test(w)?w:w.replace(/ies$|(?<=o|sh|ch|x)es$|(?<!s)s$/,"");
for(const k in idx){const r=idx[k];r.n=split(r.t+" "+r.s);r.g=r.i.map(x=>[x[0],split(x.join(" ").replace(/^raw /i,""))]);r.w=r.n.concat(...r.g.map(g=>g[1]))}
const whole=new Set(Object.values(idx).flatMap(r=>r.w).map(stem));
const has=(w,t)=>w.some(x=>!/^[a-z0-9]/.test(t)?x.includes(t):whole.has(t)?stem(x)===t:x.startsWith(t));
const words=[...new Set(Object.values(idx).flatMap(r=>r.w))].filter(w=>/^[a-z]{4,}$/.test(w));
/* one slip in a longer word: a letter missing, added, wrong or swapped */
const near=(a,b)=>{if(Math.abs(a.length-b.length)>1||a[0]!==b[0])return false;let i=0;while(i<a.length&&a[i]===b[i])i++;const x=a.slice(i),y=b.slice(i);return x.slice(1)===y||x===y.slice(1)||x.slice(1)===y.slice(1)||(x[0]===y[1]&&x[1]===y[0]&&x.slice(2)===y.slice(2))};
const find=ts=>Object.keys(idx).filter(k=>ts.every(t=>has(idx[k].w,t)));
const run=()=>{const q=box.value.trim(),ts=split(q).filter(w=>!skip.has(w)).map(stem).filter(Boolean),on=ts.length>0;document.body.classList.toggle("finding",on);$("clear").hidden=!q;
  all("#tries button").forEach(b=>b.setAttribute("aria-pressed",low(b.textContent)===low(q)));
  try{history.replaceState(null,"",location.pathname+(q?"?q="+encodeURIComponent(q):"")+(q?"":location.hash))}catch{}
  all(".why").forEach(e=>e.remove());$("h-rec").textContent=on?"Cooked":"Collections";
  $("h-rec").hidden=false;if(!on){$("found").textContent="";$("drafts")&&($("drafts").hidden=false);window.pick("all");return}
  let hit=find(ts),said="";
  if(!hit.length){const fix=ts.map(t=>find([t]).length||t.length<4?t:words.find(w=>near(stem(w),t))||t);if(fix.join()!==ts.join()){const h=find(fix.map(stem));if(h.length){hit=h;said="Nothing for “"+q+"”. Showing “"+fix.join(" ")+"”. ";ts.splice(0,ts.length,...fix.map(stem))}}}
  const show=s=>all(s).filter(a=>{const k=a.getAttribute("href").replace(".html",""),y=hit.includes(k);a.hidden=!y;
    if(y){const r=idx[k],m=ts.filter(t=>!has(r.n,t)).map(t=>r.g.filter(g=>has(g[1],t)).sort((a,b)=>a[0].length-b[0].length)[0]?.[0]).filter(Boolean);if(m.length){const e=document.createElement("span");e.className="small why";e.textContent="Has "+[...new Set(m)].join(", ");a.append(e)}}return y}).length;
  const c=show("#shelf a"),d=show("#plans a");$("shelf").hidden=!c;$("bare").hidden=c>0||!d;$("bare").textContent="Nothing I’ve cooked has this yet. What I’ve planned is below.";
  if($("drafts")){$("drafts").hidden=!d;$("none").hidden=true}$("h-rec").hidden=!c&&!d;
  $("found").textContent=hit.length?said+hit.length+(hit.length===1?" recipe":" recipes")+(c&&d?": "+c+" cooked, "+d+" not cooked yet.":c?", cooked.":", not cooked yet."):"Nothing for “"+q+"”. Try one ingredient, like squid or basil, or a style above."};
box.addEventListener("input",run);box.form.addEventListener("submit",e=>{e.preventDefault();box.blur()});
$("clear").onclick=()=>{box.value="";run();box.focus()};
all("#tries button").forEach(b=>b.onclick=()=>{box.value=low(box.value)===low(b.textContent)?"":b.textContent;run()});
$("go-search").onclick=e=>{e.preventDefault();$("find").scrollIntoView();box.focus({preventScroll:true})};
const q0=new URLSearchParams(location.search).get("q");if(q0){box.value=q0;run();$("find").scrollIntoView()}
addEventListener("pageshow",()=>{if(box.value&&!document.body.classList.contains("finding"))run()})}
