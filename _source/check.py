"""Checks the site in Chrome. Usage: python3 _source/check.py SITE_FOLDER [page ...]   (no page = every recipe page, then index, recipes and tips)
Needs Python playwright and Chrome. Set CHROME if it isn't at /usr/bin/google-chrome. To run parts side by side, name the pages and give each run its own PORT. Screenshots go to /tmp/recipe-check."""
import re,asyncio,glob,json,os,subprocess,sys
from playwright.async_api import async_playwright
SITE=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else ".");PORT=int(os.environ.get("PORT",8137));OUT="/tmp/recipe-check/";os.makedirs(OUT,exist_ok=True)
recipes=sorted(os.path.basename(f)[:-5] for f in glob.glob(SITE+"/*.html") if 'id="data"' in open(f,encoding="utf-8").read() and not f.endswith("-next.html"))   # the next cook of a dish is never in a list
pages=sys.argv[2:] or recipes+["index","recipes","tips"]
# Amounts stuck to a word: "30gbutter", "with30 g", "30 gbutter". Words are checked against the ones the recipes use, so "1 garlic" is fine.
UNITS="g|kg|oz|lb|ml|L|mm|cm|min|h|s"
def words():
    w=set()
    for n in recipes:
        d=json.loads(re.search(r'id="data">(.*?)</script>',open(f"{SITE}/{n}.html",encoding="utf-8").read(),re.S).group(1))
        s=" ".join(x for k in("I","S") for g in d[k] for r in g[1:] for x in r)
        w|=set(re.findall(r"[a-zà-ÿ]{3,}",re.sub(r"<[^>]+>|(?:\{[\d.]+\}|\d)[ \u00a0]?\S+"," ",s).lower()))
    return w
WORDS=words()
def stuck(texts):
    bad=[]
    for s in texts:
        s=re.sub(r"@\w+","",s.replace("\u2060","").replace("\u00a0"," "))
        bad+=[s[max(0,m.start()-12):m.end()+12] for m in re.finditer(r"\d[A-Za-zÀ-ÿ]|°[CF][A-Za-zÀ-ÿ]|(?<![A-Za-z])(?!v\d)[A-Za-zÀ-ÿ]+\d",s)]
        bad+=[m.group(0) for m in re.finditer(r"\d ("+UNITS+r")([a-zà-ÿ]{3,})",s) if m.group(2) in WORDS and m.group(1)+m.group(2) not in WORDS]
    return bad
TEXTS='()=>[...document.querySelectorAll("h1,h2,h3,h4,p,li,dt,dd,label span,label b,.facts span,.dish span,.tiles b")].filter(e=>!e.matches(".facts")&&!e.querySelector("p,li,span.mk")).map(e=>e.textContent)'
BLANK='()=>[...document.querySelectorAll("#ing label")].filter(l=>!l.querySelector("span").textContent.trim()||!l.querySelector("b").textContent.trim()).map(l=>l.textContent.trim()||"(all blank)")'
LAB='''async()=>{await document.fonts.load("70px Marker");const svg=document.querySelector("svg.art");if(!svg)return[];const im=svg.querySelector("image"),vb=svg.viewBox.baseVal,i=new Image();i.src=im.getAttribute("href");await i.decode();
const mk=()=>{const c=document.createElement("canvas");c.width=vb.width;c.height=vb.height;const g=c.getContext("2d");g.translate(-vb.x,-vb.y);return g};const a=mk();a.drawImage(i,0,0,+im.getAttribute("width"),+im.getAttribute("height"));const A=a.getImageData(0,0,vb.width,vb.height).data,bad=[];
for(const t of svg.querySelectorAll("text")){const c=mk(),x=+t.getAttribute("x"),y=+t.getAttribute("y"),d=+t.getAttribute("transform").match(/rotate\\(([-\\d.]+)/)[1]*Math.PI/180;c.translate(x,y);c.rotate(d);c.textAlign=t.getAttribute("text-anchor")||"start";c.font=getComputedStyle(t).fontSize+" Marker";c.fillText(t.textContent,0,0);const T=c.getImageData(0,0,vb.width,vb.height).data;let ink=0,on=0,edge=0;for(let k=3;k<T.length;k+=4)if(T[k]>100){ink++;if(A[k]>60)on++;const q=k>>2,px=q%vb.width,py=q/vb.width|0;if(px<2||px>vb.width-3||py<2||py>vb.height-3)edge++}if(on||edge)bad.push(t.textContent+": "+Math.round(100*on/ink)+"% on the drawing"+(edge?", cut at the edge":""))}return bad}'''
# What a person sees at once and a link test misses: a title running into its picture, a picture cut off, cards out of line.
TITLE="""()=>{const h=document.querySelector(".hero h1"),f=document.querySelector(".hero figure");if(!h)return[];const g=document.createRange();g.selectNodeContents(h);const b=[],W=h.parentElement.getBoundingClientRect();for(const t of g.getClientRects()){if(t.right>W.right+2)b.push("wider than its column by "+Math.round(t.right-W.right));if(f){const p=f.getBoundingClientRect();if(t.right>p.left+2&&t.left<p.right&&t.bottom>p.top+2&&t.top<p.bottom-2)b.push("over the picture")}}return[...new Set(b)]}"""
# An arrow never runs through a word, its own or another one. Bigger label type is what caused it.
ARROW="""async()=>{await document.fonts.load("88px Marker");const svg=document.querySelector("svg.art");if(!svg)return[];const bad=[],ts=[...svg.querySelectorAll("text")],ps=[...svg.querySelectorAll("path")];for(const t of ts){const b=t.getBBox(),x=+t.getAttribute("x"),y=+t.getAttribute("y"),d=-t.getAttribute("transform").match(/rotate\\(([-\\d.]+)/)[1]*Math.PI/180,f=+getComputedStyle(t).fontSize.slice(0,-2);for(const p of ps){const L=p.getTotalLength();for(let k=0;k<=L;k+=4){const q=p.getPointAtLength(k),u=x+(q.x-x)*Math.cos(d)-(q.y-y)*Math.sin(d),v=y+(q.x-x)*Math.sin(d)+(q.y-y)*Math.cos(d);if(u>b.x-4&&u<b.x+b.width+4&&v>y-f*.62&&v<y+f*.3){bad.push(t.textContent);break}}}}return[...new Set(bad)]}"""
ROWS="""()=>{const b=[],c=[...document.querySelectorAll(".six .dish")].map(a=>({n:a.querySelector(".mk").textContent,p:a.querySelector("img").getBoundingClientRect(),m:a.querySelector(".mk").getBoundingClientRect(),s:a.querySelector(".small").getBoundingClientRect()}));const rows={};c.forEach(x=>(rows[Math.round(x.p.top/20)]??=[]).push(x));for(const r of Object.values(rows))for(const k of["p","m","s"])if(Math.max(...r.map(x=>x[k].top))-Math.min(...r.map(x=>x[k].top))>1.5)b.push("not in line: "+r.map(x=>x.n).join(", "));const n=Object.values(rows).map(r=>r.length);if(innerWidth>560&&n.join()!="3,3")b.push("rows of "+n);if(innerWidth>1100){const e=Math.max(...[...document.querySelectorAll(".top .small")].map(x=>x.getBoundingClientRect().bottom))+scrollY;if(e>innerHeight)b.push("the front dishes don't fit one screen: "+Math.round(e)+" of "+innerHeight)}return b}"""
# A name in the sketch is pressed where a person would: on the word, not on the middle of its arrow.
async def press(pg,b,sel):
    if sel!=".tap":await b.click();return
    r=await b.locator("rect").bounding_box();await pg.mouse.click(r["x"]+r["width"]/2,r["y"]+r["height"]/2)
fails=0
def ok(name,good,info=""):
    global fails
    if not good:fails+=1;print("  FAIL",name,info)
# Every card works, every tile and button shows what it says, no dead links.
async def links(pg):
    hrefs=await pg.evaluate('()=>[...document.querySelectorAll("a[href]")].map(a=>a.getAttribute("href"))')
    dead=[h for h in hrefs if not h.startswith(("http","#","mailto:")) and not os.path.exists(f"{SITE}/{h.split('#')[0].split('?')[0]}")]
    ok("dead links",not dead,dead[:4])
    gone=await pg.evaluate('()=>[...document.querySelectorAll("a[href^=\'#\']")].map(a=>a.getAttribute("href").slice(1)).filter(i=>!document.getElementById(i))');ok("links on the page",not gone,gone)
CARDS="""async()=>{const b=[];for(const a of document.querySelectorAll(".dish")){const n=a.querySelector(".mk")?.textContent.trim(),s=a.querySelector(".small")?.textContent||"",i=a.querySelector("img");if(!n)b.push(a.getAttribute("href")+": no name");if(!/^[1-9]\\d* ingredients?, \\S/.test(s))b.push(n+": "+s);if(i){i.loading="eager";await i.decode().catch(()=>b.push(n+": no picture"))}}return b}"""
async def front(pg):
    await links(pg);bad=await pg.evaluate(CARDS);ok("cards",not bad,bad[:4]);n=await pg.locator(".dish").count();ok("one big dish and six small ones",n==7,n);bad=await pg.evaluate(ROWS);ok("dishes in line",not bad,bad)
    if pg.viewport_size["width"]==1280:await pg.set_viewport_size({"width":1190,"height":650});await pg.wait_for_timeout(150);bad=await pg.evaluate(ROWS);ok("dishes in line on a small laptop",not bad,bad)
    ok("nothing uncooked on the homepage",not await pg.locator("#plans,#drafts").count());ok("a way to all the recipes",await pg.locator('.more a[href="recipes.html"]').is_visible())
    await pg.goto(f"http://127.0.0.1:{PORT}/index.html?q=miso");await pg.wait_for_url("**/recipes.html?q=miso");ok("old search links still work",await pg.locator("#found").inner_text()!="")
async def home(pg):
    await links(pg)
    bad=await pg.evaluate(CARDS);ok("cards",not bad,bad[:4])
    got=await pg.evaluate('()=>[...document.querySelectorAll("#shelf a,#plans a")].map(a=>a.getAttribute("href").replace(".html",""))');ok("every recipe is listed once",sorted(got)==recipes,sorted(set(got)^set(recipes)))
    see=lambda q:pg.evaluate(f"[...document.querySelectorAll('{q}')].filter(a=>a.offsetParent).length")
    for b in await pg.locator(".tiles button").all():
        t=" ".join((await b.inner_text()).split());m=int(re.search(r"(\d+) (?:recipes?|not cooked yet)$",t).group(1));await b.click();s,d=await see("#shelf a"),await see("#plans a")
        ok("tile "+t,(d==m and s==0 and await pg.locator("#bare").is_visible()) if t.endswith("not cooked yet") else s==m,(s,d));ok("drafts for "+t,(d>0)!=(await pg.locator("#none").is_visible()),d)
    for b in await pg.locator("#pc button").all():
        t=await b.inner_text();await b.click();ok("button "+t,await see("#plans a")>0)
    await search(pg)
# The search: every dish is found by its name, every shortcut finds something, nonsense says so, and Clear brings everything back.
async def search(pg):
    see=lambda:pg.evaluate('()=>[...document.querySelectorAll("#shelf a,#plans a")].filter(a=>a.offsetParent).map(a=>a.getAttribute("href").replace(".html",""))')
    names=await pg.evaluate('()=>[...document.querySelectorAll("#shelf a,#plans a")].map(a=>[a.getAttribute("href").replace(".html",""),a.querySelector(".mk").textContent])')
    miss=[]
    for k,n in names:
        await pg.fill("#q",n)
        if k not in await see():miss.append(n)
    ok("search by name",not miss,miss[:4])
    for b in await pg.locator("#tries button").all():
        t=await b.inner_text();await b.click();n=await see();ok("shortcut "+t,n and (await pg.locator("#found").inner_text()).startswith(f"{len(n)} recipe"),n)
    for q,want in(("prawns","seafood-pasta"),("brulee","creme-brulee"),("green onion","sake-clam-soup"),("TOMATOES","pizzetta"),("samon","salmon-ochazuke"),("soup","golden-soup")):
        await pg.fill("#q",q);ok("search "+q,want in await see())
    await pg.fill("#q","qzxv");ok("nothing found says so",not await see() and "Nothing for" in await pg.locator("#found").inner_text())
    for q in("nut free","gluten free","vegetarian","vegan"):await pg.fill("#q",q);ok("no promise about "+q,not await see(),await see())
    ok("no sideways scroll in search",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    await pg.click("#clear");ok("clear",len(await see())==len(names) and await pg.locator(".tiles").is_visible() and await pg.locator(".why").count()==0 and await pg.locator("#h-rec").is_visible())
async def tips(pg):
    await links(pg)
    bad=await pg.evaluate('()=>[...document.querySelectorAll(".tg")].flatMap(g=>{const t=[...g.querySelectorAll("dl>div")];return(t.length&&g.querySelector("h2").textContent.trim()?[]:["empty group"]).concat(t.filter(d=>!d.querySelector("dt")?.textContent.trim()||!d.querySelector("dd")?.textContent.trim()).map(d=>d.textContent||"blank tip"))})');n=await pg.locator(".tg dt").count()
    ok("tips",n>0 and not bad,bad[:4]);ok("credit for the video",await pg.locator(".credit a").count()>0)
    see=lambda:pg.evaluate('()=>[...document.querySelectorAll(".tg dt")].filter(e=>e.offsetParent).map(e=>e.textContent)');names=await see();miss=[]
    for t in names:
        await pg.fill("#q",t)
        if t not in await see():miss.append(t)
    ok("every tip is found by its title",not miss,miss[:4])
    for b in await pg.locator("#tries button").all():
        t=await b.inner_text();await b.click();g=await see();ok("tips shortcut "+t,0<len(g)<len(names) and (await pg.locator("#found").inner_text()).startswith(f"{len(g)} tip"),g)
    for q,want in(("garlick","Peel a lot of garlic"),("lemon","Zest first, then juice"),("mayonnaise","The mayo split"),("too salty","It’s too salty"),("EGGS","Crack eggs on the counter")):
        await pg.fill("#q",q);ok("tips search "+q,want in await see(),await see())
    await pg.fill("#q","qzxv");ok("no tip found says so",not await see() and not await pg.locator(".tg:visible").count() and "Nothing for" in await pg.locator("#found").inner_text())
    ok("no sideways scroll in tips search",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"));await pg.click("#clear");ok("clear brings every tip back",await see()==names)
# A new line in the brown Next cook box once kept the dark text color of the tan page.
READ="""(()=>{const v=document.querySelector('#next-v');if(!v)return [];const L=s=>{const c=s.match(/[\\d.]+/g).slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*c[0]+.7152*c[1]+.0722*c[2]},B=e=>{for(;e;e=e.parentElement){const s=getComputedStyle(e).backgroundColor;if(!/, 0\\)$|transparent/.test(s))return L(s)}return 1};return [...v.querySelectorAll('h2,p,dt,dd,figcaption,a')].filter(e=>e.textContent.trim()).filter(e=>{const c=L(getComputedStyle(e).color),b=B(e);return (Math.max(b,c)+.05)/(Math.min(b,c)+.05)<4.5}).map(e=>e.textContent.slice(0,40))})()"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome"),args=["--no-sandbox"])
    for n in pages:
      for size,w,h in(("desk",1280,800),("tablet",820,1100),("phone",390,844),("small",360,640)):
        print(n,size);cx=await b.new_context(viewport={"width":w,"height":h},accept_downloads=True,reduced_motion="reduce");pg=await cx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://127.0.0.1:{PORT}/{n}.html");await pg.wait_for_timeout(300);await pg.add_style_tag(content="html{scroll-behavior:auto!important}")
        bad=await pg.evaluate(LAB);ok("labels",not bad,bad);bad=await pg.evaluate(TITLE);ok("title",not bad,bad);bad=await pg.evaluate(ARROW);ok("arrow through a word",not bad,bad);ok("menu line under the title",n in("index","recipes","tips") or await pg.locator(".hero .menu span").count()>1 or await pg.locator(".hero").count()==0);x=await pg.evaluate("new Set([...document.querySelectorAll('.menu span')].map(e=>Math.round(e.getBoundingClientRect().top))).size");ok("menu line on one line",x<2,x);
        for mi,ms in [(k,s) for s in(".more button",".tap") for k in range(await pg.locator(s).count())]:
            await pg.evaluate("scrollTo(0,0)");mb=pg.locator(ms).nth(mi);mn=(await mb.text_content()).strip();my=await pg.evaluate("[document.querySelector('.hero h1').getBoundingClientRect().top+scrollY,(document.querySelector('.hero svg')||document.querySelector('.hero h1')).getBoundingClientRect().top+scrollY]");await press(pg,mb,ms);await pg.wait_for_timeout(80);mz=await pg.evaluate("[...[document.querySelector('.hero h1').getBoundingClientRect().top+scrollY,(document.querySelector('.hero svg')||document.querySelector('.hero h1')).getBoundingClientRect().top+scrollY],document.querySelectorAll('"+(".more" if ms[1]=="m" else ".bite")+" .card:not([hidden])').length,document.documentElement.scrollWidth]");mc=await pg.evaluate("[...document.querySelectorAll('.hero .card:not([hidden])')].map(e=>e.getBoundingClientRect()).every(r=>r.height>20&&r.top>40&&r.top<innerHeight-60)");ok(mn+" opens one note, in view, nothing jumps",(abs(mz[0]-my[0])<2 or w<=760) and abs(mz[1]-my[1])<2 and mz[2]==1 and mz[3]==w and (mc or ms[1]=="m"),[my,mz,mc]);await pg.evaluate("scrollTo(0,0)");await press(pg,mb,ms);ok(mn+" closes",not await pg.locator(".hero .card:visible").count());await pg.evaluate("document.querySelectorAll('.hero>*').forEach(e=>e.style.alignSelf=e.style.marginTop='')")
        if await pg.locator(".how").count():
            await pg.evaluate("scrollTo(0,0);navigator.clipboard.writeText=t=>{window.__c=t;return Promise.resolve()}");await pg.click(".how");ok("how to use opens",await pg.locator("#how").is_visible());await pg.click("#copy-recipe");x=await pg.evaluate("[window.__c||'',[...document.querySelectorAll('#ing b')].map(e=>e.textContent.replace(/[\\u2060]/g,'').replace(/\\u00a0/g,' ')),[...document.querySelectorAll('#steps h4')].map(e=>e.textContent)]")
            ok("the copied recipe has every amount and step",all(v in x[0] for v in x[1]+x[2]) and "From " in x[0] and not re.search(r"[{}\[\]|*<>]",x[0]),[v for v in x[1]+x[2] if v not in x[0]][:4] or re.findall(r".{15}[{}\[\]|*<>].{10}",x[0])[:4]);await pg.click(".how");x=await pg.evaluate("getComputedStyle(document.querySelector('#tasting p')).textAlign");bad=await pg.evaluate("document.querySelector('main,body').innerText.match(/.{0,20}[{}].{0,12}/g)||[]");ok("no stray brackets on the page",not bad,bad[:3]);ok("tasting notes read from the left",x in("start","left"),x);await pg.evaluate("document.querySelectorAll('.hero>*').forEach(e=>e.style.alignSelf=e.style.marginTop='')")
        if await pg.locator(".tap").count():
            x=await pg.evaluate("[...document.querySelectorAll('.tap')].map(g=>[g.querySelector('text').textContent,g.querySelector('rect').getBoundingClientRect()]).filter(([t,r])=>r.height<40||r.width<40).map(([t])=>t)");ok("names big enough to tap",not x,x)
            await pg.locator(".tap").first.focus();await pg.keyboard.press("Enter");ok("a name opens from the keyboard",await pg.locator(".bite .card:visible").count()==1);x=await pg.evaluate("(()=>{const s=new Set([...document.querySelectorAll('.tap,.also button')].map(e=>e.getAttribute('aria-controls')));return [...document.querySelectorAll('.bite .card')].filter(c=>!s.has(c.id)).map(c=>c.textContent.slice(0,30))})()");ok("every note can be reached",not x,x)
            if await pg.locator(".also button").count():await pg.locator(".also button").last.click();await pg.wait_for_timeout(80);ok("not in the sketch opens one note",await pg.locator(".bite .card:visible").count()==1)
            await pg.evaluate("scrollTo(0,0)")
        bad=await pg.evaluate(READ);ok("text you can read in the brown box",not bad,bad)
        ok("sideways scroll",await pg.evaluate("document.documentElement.scrollWidth")==w);await pg.screenshot(path=f"{OUT}{n}-{size}-top.png")
        await pg.evaluate("scrollTo(0,1500)");await pg.wait_for_timeout(120);r=await pg.evaluate("[scrollY,document.querySelector('header').getBoundingClientRect().top]");ok("the top bar stays when you scroll",r[0]>200 and abs(r[1])<1,r);await pg.screenshot(path=f"{OUT}{n}-{size}-down.png");await pg.evaluate("scrollTo(0,0)")
        if n=="index":await pg.evaluate("scrollTo(0,1500)");await pg.click("header .mk");await pg.wait_for_timeout(120);ok("his name goes back up",await pg.evaluate("scrollY")<5)
        if n in("index","recipes","tips"):await{"index":front,"recipes":home,"tips":tips}[n](pg);ok("amounts stuck to a word",not(x:=stuck(await pg.evaluate(TEXTS))),x[:4]);ok("script errors",not errs,errs);await cx.close();continue
        x=await pg.evaluate(BLANK);ok("blank ingredient",not x,x);x=stuck(await pg.evaluate(TEXTS));ok("amounts stuck to a word",not x,x[:4])
        for a in await pg.locator('header nav a[href^="#"]').all():
          if await a.is_visible():
            i=(await a.get_attribute("href"))[1:];await a.click();await pg.wait_for_timeout(80);r=await pg.evaluate(f"[document.getElementById('{i}').getBoundingClientRect().top,document.querySelector('header').getBoundingClientRect().bottom]");ok("link #"+i,r[0]>=r[1]-1,r)
        if await pg.locator("#steps .pt").count()==0:ok("Purpose, Tips and notes",False,"missing");await cx.close();continue
        await pg.locator('#steps [data-o="note"]').first.click();await pg.keyboard.type("test note");ok("collapse all shows",await pg.locator(".mrow .all").is_visible());await pg.locator(".mrow .all").click();ok("collapse all works",await pg.locator("#steps textarea,.slip").count()==0)
        await pg.reload();ok("note kept after reload",await pg.locator('#steps [data-o="note"]').first.inner_text()=="Your note")
        if await pg.locator("#more").is_visible():await pg.click("#more");x=await pg.locator("#n").inner_text();await pg.reload();ok("servings kept with the notes",await pg.locator("#n").inner_text()==x,x)
        txt="document.querySelector('main').textContent";was=await pg.evaluate(txt);await pg.click('[data-u="oz"]');now=await pg.evaluate(txt);left=[m.group(0) for m in re.finditer(r"([\d.]+)[ \u00a0]g\b",now) if float(m.group(1))>=1];ok("oz and °F",not left and "°C" not in now.replace("g, °C",""),left[:4]);x=stuck(await pg.evaluate(TEXTS));ok("amounts stuck to a word, oz",not x,x[:4]);await pg.click('[data-u="g"]');ok("back to g and °C",await pg.evaluate(txt)==was)
        await pg.click("#start");steps=await pg.evaluate("JSON.parse(document.getElementById('data').textContent).S.flatMap(g=>g.slice(1)).length");timed=False
        for s in range(steps):
          for o in("0","1"):
            x=pg.locator(f'#one [data-o="{o}"]')
            if await x.count():await x.click();ok(f"step {s+1} line opens",await pg.locator("#one .slip").count()==1)
          if not timed and await pg.locator("#one .t").count():await pg.locator("#one .t").first.click();timed=True;ok("timer in the tab title",":" in await pg.title());await pg.screenshot(path=f"{OUT}{n}-{size}-cook.png")
          await pg.click("#next")
        await pg.fill('#one [data-f="taste"]',"test taste")
        tick=pg.locator("#one [data-n]");ticked=await tick.count()>0
        if ticked:await tick.check()
        await pg.evaluate("navigator.clipboard.writeText=t=>{window.__n=t;return Promise.resolve()}");await pg.click('#one [data-x="copy"]');await pg.wait_for_timeout(50);x=await pg.evaluate("window.__n||''");ok("copy gives only the notes","test note" in x and "test taste" in x and "## Ingredients" not in x,x[:200])
        want=await pg.evaluate("[[...document.querySelectorAll('#ing label b')].map(e=>e.textContent.replace(/[\\u2060]/g,'').replace(/\\u00a0/g,' ').trim()),[...document.querySelectorAll('#steps h4')].map((e,i)=>(i+1)+'. '+e.textContent.replace(/[\\u2060]/g,'').replace(/\\u00a0/g,' ').trim())]")
        async with pg.expect_download() as d:await pg.click('#one [data-x="file"]')
        t=open(await (await d.value).path(),encoding="utf-8").read();ok("notes file","test note" in t and "test taste" in t,t)
        miss=[v for v in want[0]+want[1] if v not in t];ok("the file has the whole recipe",want[0] and want[1] and not miss,miss[:4]);at=[t.find(v) for v in want[1]]+[t.find("## Tasting")];ok("the note sits under its step",at==sorted(at) and at[0]<t.find("> **My note:** test note")<at[1],at[:3]);x=re.findall(r".{0,15}(?:[{}|<]|undefined|NaN|\u2060).{0,10}",t);ok("no code in the file",not x,x[:3]);ok("Next cook changes only when ticked",("## Next cook changes" in t)==ticked);ok("the tick box is right above the buttons",not ticked or await pg.evaluate("document.querySelector('#one .ck').nextElementSibling.matches('.out')"))
        # the next cook of a dish: the button leads there, the page leads back, and its notes file says what it is
        if await pg.locator("#next-v .todo a").count():
            x=await pg.locator("#next-v .todo a").get_attribute("href");ok("the next cook has its page",x==n+"-next.html" and os.path.exists(os.path.join(SITE,x)),x);ok("no tick box when the next cook has its own page",not ticked)
        if n.endswith("-next"):ok("the next cook links back",await pg.locator(f'.from a[href="{n[:-5]}.html"]').count()==1);g=await pg.locator(".goal dd").all_inner_texts();ok("the next cook has a problem and a goal, and the file has both",len(g)==2 and all(x and x in t for x in g),str(g)[:200]);ok("the file says it is the next cook","the next cook after v" in t,t[:300])
        ok("script errors",not errs,errs);await cx.close()
    await b.close()
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--bind","127.0.0.1","-d",SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
  import time;time.sleep(1);asyncio.run(main())
finally:srv.terminate()
print("FAILS:",fails)
