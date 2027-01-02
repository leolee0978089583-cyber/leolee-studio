/* Search on the Tips page. Every word you type has to be in the tip, and the start of a word is enough. One slip in a longer word is fine. */
{const $=i=>document.getElementById(i),all=(s,r=document)=>[...r.querySelectorAll(s)],box=$("q");
const low=s=>s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[’']/g,""),split=s=>low(s).match(/[a-z0-9]+|\p{L}+/gu)||[];
const skip=new Set("with and the a an in of for or to my is it its i how do tip tips".split(" ")),stem=w=>!/^[a-z]{4,}$/.test(w)?w:w.replace(/ies$|(?<=o|sh|ch|x)es$|(?<!s)s$/,"");
const T=all(".tg dl>div").map(e=>({e,w:split(e.textContent+" "+e.dataset.also)})),words=[...new Set(T.flatMap(t=>t.w))].filter(w=>/^[a-z]{4,}$/.test(w));
const has=(w,t)=>w.some(x=>t.length<3?x===t||stem(x)===t:x.startsWith(t)),find=ts=>T.filter(x=>ts.every(t=>has(x.w,t)));
const near=(a,b)=>{if(Math.abs(a.length-b.length)>1||a[0]!==b[0])return false;let i=0;while(i<a.length&&a[i]===b[i])i++;const x=a.slice(i),y=b.slice(i);return x.slice(1)===y||x===y.slice(1)||x.slice(1)===y.slice(1)||(x[0]===y[1]&&x[1]===y[0]&&x.slice(2)===y.slice(2))};
const run=()=>{const q=box.value.trim(),ts=split(q).filter(w=>!skip.has(w)).map(stem).filter(Boolean),on=ts.length>0;$("clear").hidden=!q;
  all("#tries button").forEach(b=>b.setAttribute("aria-pressed",low(b.textContent)===low(q)));
  try{history.replaceState(null,"",location.pathname+(q?"?q="+encodeURIComponent(q):""))}catch{}
  let hit=on?find(ts):T,said="";
  if(!hit.length){const fix=ts.map(t=>find([t]).length||t.length<4?t:words.find(w=>near(stem(w),t))||t);if(fix.join()!==ts.join()){const h=find(fix.map(stem));if(h.length){hit=h;said="Nothing for “"+q+"”. Showing “"+fix.join(" ")+"”. "}}}
  T.forEach(t=>t.e.hidden=!hit.includes(t));all(".tg").forEach(g=>g.hidden=!g.querySelector("dl>div:not([hidden])"));
  $("found").textContent=!on?"":hit.length?said+hit.length+(hit.length===1?" tip.":" tips."):"Nothing for “"+q+"”. Try one thing, like garlic or egg."};
box.addEventListener("input",run);box.form.addEventListener("submit",e=>{e.preventDefault();box.blur()});
$("clear").onclick=()=>{box.value="";run();box.focus()};
all("#tries button").forEach(b=>b.onclick=()=>{box.value=low(box.value)===low(b.textContent)?"":b.textContent;run()});
const q0=new URLSearchParams(location.search).get("q");if(q0){box.value=q0;run()}
addEventListener("pageshow",()=>{if(box.value)run()})}
