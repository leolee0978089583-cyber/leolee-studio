"""Checks recipe pages in Chrome. Usage: python3 _source/check.py SITE_FOLDER [page ...]   (no page = every recipe page)
Needs Python playwright and Chrome. Set CHROME if it isn't at /usr/bin/google-chrome. Screenshots go to /tmp/recipe-check."""
import re,asyncio,glob,os,subprocess,sys
from playwright.async_api import async_playwright
SITE=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else ".");OUT="/tmp/recipe-check/";os.makedirs(OUT,exist_ok=True)
pages=sys.argv[2:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(SITE+"/*.html") if 'id="data"' in open(f,encoding="utf-8").read())
LAB='''async()=>{await document.fonts.load("70px Marker");const svg=document.querySelector("svg.art");if(!svg)return[];const im=svg.querySelector("image"),vb=svg.viewBox.baseVal,i=new Image();i.src=im.getAttribute("href");await i.decode();
const mk=()=>{const c=document.createElement("canvas");c.width=vb.width;c.height=vb.height;const g=c.getContext("2d");g.translate(-vb.x,-vb.y);return g};const a=mk();a.drawImage(i,0,0,+im.getAttribute("width"),+im.getAttribute("height"));const A=a.getImageData(0,0,vb.width,vb.height).data,bad=[];
for(const t of svg.querySelectorAll("text")){const c=mk(),x=+t.getAttribute("x"),y=+t.getAttribute("y"),d=+t.getAttribute("transform").match(/rotate\\(([-\\d.]+)/)[1]*Math.PI/180;c.translate(x,y);c.rotate(d);c.textAlign=t.getAttribute("text-anchor")||"start";c.font=getComputedStyle(t).fontSize+" Marker";c.fillText(t.textContent,0,0);const T=c.getImageData(0,0,vb.width,vb.height).data;let ink=0,on=0,edge=0;for(let k=3;k<T.length;k+=4)if(T[k]>100){ink++;if(A[k]>60)on++;const q=k>>2,px=q%vb.width,py=q/vb.width|0;if(px<2||px>vb.width-3||py<2||py>vb.height-3)edge++}if(on||edge)bad.push(t.textContent+": "+Math.round(100*on/ink)+"% on the drawing"+(edge?", cut at the edge":""))}return bad}'''
fails=0
def ok(name,good,info=""):
    global fails
    if not good:fails+=1;print("  FAIL",name,info)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome"),args=["--no-sandbox"])
    for n in pages:
      for size,w,h in(("desk",1280,800),("tablet",820,1100),("phone",390,844),("small",360,640)):
        print(n,size);cx=await b.new_context(viewport={"width":w,"height":h},accept_downloads=True);pg=await cx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://127.0.0.1:8137/{n}.html");await pg.wait_for_timeout(300);await pg.add_style_tag(content="html{scroll-behavior:auto!important}")
        bad=await pg.evaluate(LAB);ok("labels",not bad,bad);ok("sideways scroll",await pg.evaluate("document.documentElement.scrollWidth")==w);await pg.screenshot(path=f"{OUT}{n}-{size}-top.png")
        for a in await pg.locator('header nav a[href^="#"]').all():
          if await a.is_visible():
            i=(await a.get_attribute("href"))[1:];await a.click();await pg.wait_for_timeout(80);r=await pg.evaluate(f"[document.getElementById('{i}').getBoundingClientRect().top,document.querySelector('header').getBoundingClientRect().bottom]");ok("link #"+i,r[0]>=r[1]-1,r)
        if await pg.locator("#steps .pt").count()==0:ok("Purpose, Tips and notes",False,"missing");await cx.close();continue
        await pg.locator('#steps [data-o="note"]').first.click();await pg.keyboard.type("test note");ok("collapse all shows",await pg.locator(".mrow .all").is_visible());await pg.locator(".mrow .all").click();ok("collapse all works",await pg.locator("#steps textarea,.slip").count()==0)
        await pg.reload();ok("note kept after reload",await pg.locator('#steps [data-o="note"]').first.inner_text()=="Your note")
        txt="document.querySelector('main').textContent";was=await pg.evaluate(txt);await pg.click('[data-u="oz"]');now=await pg.evaluate(txt);left=[m.group(0) for m in re.finditer(r"([\d.]+)[ \u00a0]g\b",now) if float(m.group(1))>=1];ok("oz and °F",not left and "°C" not in now.replace("g, °C",""),left[:4]);await pg.click('[data-u="g"]');ok("back to g and °C",await pg.evaluate(txt)==was)
        await pg.click("#start");steps=await pg.evaluate("JSON.parse(document.getElementById('data').textContent).S.flatMap(g=>g.slice(1)).length");timed=False
        for s in range(steps):
          for o in("0","1"):
            x=pg.locator(f'#one [data-o="{o}"]')
            if await x.count():await x.click();ok(f"step {s+1} line opens",await pg.locator("#one .slip").count()==1)
          if not timed and await pg.locator("#one .t").count():await pg.locator("#one .t").first.click();timed=True;ok("timer in the tab title",":" in await pg.title());await pg.screenshot(path=f"{OUT}{n}-{size}-cook.png")
          await pg.click("#next")
        await pg.fill('#one [data-f="taste"]',"test taste")
        async with pg.expect_download() as d:await pg.click('#one [data-x="file"]')
        t=open(await (await d.value).path(),encoding="utf-8").read();ok("notes file","test note" in t and "test taste" in t,t)
        ok("script errors",not errs,errs);await cx.close()
    await b.close()
srv=subprocess.Popen([sys.executable,"-m","http.server","8137","--bind","127.0.0.1","-d",SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
  import time;time.sleep(1);asyncio.run(main())
finally:srv.terminate()
print("FAILS:",fails)
