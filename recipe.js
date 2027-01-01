{const R=JSON.parse(document.getElementById("data").textContent),$=i=>document.getElementById(i);let n=R.base,U=()=>(R.unit||["serving","servings"])[n==1?0:1],at=0,lock=null,ac;
const f=x=>{const v=x*n/R.base;return v>=100?Math.round(v):v>=10?+(Math.round(v*2)/2).toFixed(1):+v.toFixed(1)};
const fill=s=>s.replace(/\{([\d.]+)\}/g,(_,x)=>f(+x)).replace(/(\d)–(\d)/g,"$1\u2060–\u2060$2").replace(/(\d) (?=(g|min|s|h|cm|mm)\b|°C)/g,"$1\u00a0").replace(/\*(.+?)\*/g,"<b>$1</b>").replace(/\[(\d+)\|(.+?)\]([.,]?)/g,'<span class="nw"><button class="t" data-s="$1" aria-label="Start a timer: $2">$2</button>$3</span>');
const list=s=>`<ul>${s.slice(1).map(b=>`<li>${fill(b)}</li>`).join("")}</ul>`,flat=R.S.flatMap(g=>g.slice(1));
$("ing").innerHTML=R.I.map((g,a)=>`<div class="grp"><h3>${g[0]}</h3>${g.slice(1).map((r,b)=>`<label><input type="checkbox" id="i${a}-${b}"><span data-t="${r[0]}"></span><b data-t="${r[1]}"></b></label>`).join("")}</div>`).join("");
const draw=()=>{$("n").value=n;$("unit").textContent=U();$("less").disabled=n<2;$("more").disabled=n>11;let k=0;
document.querySelectorAll("[data-t]").forEach(e=>e.innerHTML=fill(e.dataset.t));
$("steps").innerHTML=R.S.map(g=>`${g[0]?`<h3>${g[0]}</h3>`:""}<ol>${g.slice(1).map(s=>`<li data-k="${k}"><span class="no">${++k}</span><div><h4>${s[0]}</h4>${list(s)}</div></li>`).join("")}</ol>`).join("")};
$("less").onclick=()=>{if(n>1){n--;draw()}};$("more").onclick=()=>{if(n<12){n++;draw()}};
const show=()=>{const s=flat[at];$("pos").textContent=`Step ${at+1} of ${flat.length}, for ${n}${R.unit?" "+U():""}`;$("one").innerHTML=`<h2>${s[0]}</h2>${list(s)}`;$("one").scrollTop=0;$("prev").disabled=!at;$("next").textContent=at==flat.length-1?"Done":"Next step"};
const go=d=>{if(at+d>=flat.length){at=0;$("dlg").close();return}at=Math.max(0,at+d);show()};
$("start").onclick=async()=>{show();$("dlg").showModal();$("dlg").append($("tray"));$("next").focus();try{lock=await navigator.wakeLock.request("screen")}catch{}};
$("close").onclick=()=>$("dlg").close();$("prev").onclick=()=>go(-1);$("next").onclick=()=>go(1);
$("dlg").addEventListener("close",()=>{document.body.append($("tray"));lock?.release().catch(()=>{});lock=null});
$("dlg").addEventListener("keydown",e=>{if(e.key=="ArrowRight")go(1);if(e.key=="ArrowLeft")go(-1)});
const T=[],clock=s=>{const h=s/3600|0,m=(s%3600)/60|0;return(h?h+":"+String(m).padStart(2,0):m)+":"+String(s%60).padStart(2,0)};
const beep=()=>{try{[0,.3,.6].forEach(d=>{const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=880;g.gain.value=.2;o.connect(g).connect(ac.destination);o.start(ac.currentTime+d);o.stop(ac.currentTime+d+.16)})}catch{}};
document.addEventListener("click",e=>{const b=e.target.closest(".t");if(!b)return;try{ac??=new AudioContext();ac.resume()}catch{}
const li=b.closest("[data-k]"),k=li?+li.dataset.k:at,el=document.createElement("div");el.className="run";el.innerHTML=`<span>Step ${k+1}<br>${flat[k][0]}</span><b></b><button>Stop</button>`;
const t={end:Date.now()+b.dataset.s*1000,el};el.querySelector("button").onclick=()=>{el.remove();T.splice(T.indexOf(t),1)};T.push(t);$("tray").append(el);tick()});
const tick=()=>T.forEach(t=>{const s=Math.max(0,Math.ceil((t.end-Date.now())/1000));t.el.querySelector("b").textContent=s?clock(s):"Done";if(!s&&!t.ok){t.ok=1;t.el.classList.add("done");t.el.querySelector("button").textContent="Clear";$("say").textContent=flat.length&&t.el.querySelector("span").textContent+" timer done";beep()}});
setInterval(tick,250);draw()}
