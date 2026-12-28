"""python3 src/build.py  ->  index.html"""
import base64, html, math, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from papers import SERIES, PAPERS, BY
import motifs
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
e = html.escape
S = lambda s: [p for p in PAPERS if p["series"] == s]
rd = lambda f: open(os.path.join(ROOT, "src", f), encoding="utf8").read()

def fonts():
    o = ""
    for fam, f, w, st in [("Bodoni Moda","bodoni-moda-latin-500-italic",500,"italic"),("Bodoni Moda","bodoni-moda-latin-500-normal",500,"normal"),
        ("Hanken Grotesk","hanken-grotesk-latin-400-normal",400,"normal"),("Hanken Grotesk","hanken-grotesk-latin-600-normal",600,"normal"),
        ("Hammersmith One","hammersmith-one-latin-400-normal",400,"normal"),("Overpass","overpass-latin-400-normal",400,"normal"),("Overpass","overpass-latin-700-normal",700,"normal"),
        ("Young Serif","young-serif-latin-400-normal",400,"normal"),("Newsreader","newsreader-latin-400-normal",400,"normal"),("Newsreader","newsreader-latin-400-italic",400,"italic"),("Newsreader","newsreader-latin-600-normal",600,"normal")]:
        b = base64.b64encode(open(f"{ROOT}/fonts/{f}.woff2","rb").read()).decode()
        o += f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};font-display:swap;src:url(data:font/woff2;base64,{b}) format('woff2')}}\n"
    return o

def entry(p, v, extra="", tag="h3"):
    return f'''<article id="{v}-{p['id']}" class="entry s-{p['series']}">{extra}<div class="body"><{tag}><a href="{p['page']}">{e(p['title'])}</a></{tag}>
<p class="sub">{e(p['sub'])}</p><p class="sum">{e(p['text'])}</p>
<p class="links"><a href="{p['page']}">Read the {"poem" if p["id"]=="temujin" else "paper"}</a><a href="{p['git']}">GitHub repo</a></p></div></article>'''

# ---------- atlas ----------
FIG = {"exec":("The Arrow",80,110),"risk":("The Arc",650,250),"weights":("The Scales",1122,212),"mcmc":("The Wanderer",70,765),
       "maths":("The Triangle",893,574),"machine":("The Ladder",1105,455),"else":("The Strays",1215,780)}
STAR = { # x, y, label side, label lines
"lifecycle":(90,215,"b","Order & Trade|Lifecycle"),"fill":(225,185,"t","Anatomy of a Fill"),"sharded":(370,150,"t","Sharded Ticks"),"watched":(345,275,"b","Watched Ticks"),
"var":(520,280,"b","Market Risk VaR"),"xva":(610,165,"l","xVA"),"pretrade":(730,115,"t","Pre-Trade Risk"),"path":(850,165,"r","Path Risk"),"cash":(930,280,"b","Intraday Liquidity"),
"motion":(1190,100,"t","Weights in Motion"),"errorbars":(1070,200,"b","Weights with|Error Bars"),"hidden":(1310,200,"b","Weights with a|Hidden State"),"bayeshidden":(1190,320,"b","Bayesian Weights with|a Hidden State"),
"mh":(100,520,"b","Metropolis–Hastings"),"gibbs":(190,425,"t","Gibbs Sampling"),"grad":(265,560,"b","Gradients"),"slice":(385,455,"t","Slice & Tempering"),"flow":(440,610,"r","Order-Flow|Models"),"particle":(315,690,"b","Latent States, Online"),
"autodiff":(680,430,"r","Automatic Differentiation"),"jacobian":(680,520,"l","Jacobian"),"cholesky":(680,610,"l","Cholesky"),"givens":(680,700,"l","Givens Rotation"),
"householder":(790,700,"b","Householder"),"reg":(900,700,"t","Regularization"),"vc":(1010,700,"b","VC Theory"),"kalman":(900,610,"r","Kalman Filter"),"eigen":(790,520,"r","Eigen & SVD"),
"beyond":(450,245,"b","Beyond 3.x"),"wire":(1020,430,"t","Below the Wire"),"metal":(1140,515,"b","Close to the Metal"),"cuda":(1290,470,"b","GPU Compute"),
"temujin":(1010,800,"b","Temüjin & Borte"),"ecg":(1150,730,"b","Twelve Leads"),"nuclear":(1310,660,"t","Nuclear Fuel|Bottleneck")}
EDGE = {"exec":["lifecycle fill sharded beyond","fill watched"],"risk":["var xva pretrade path cash"],"weights":["motion errorbars bayeshidden hidden motion"],
 "mcmc":["mh gibbs grad slice flow particle"],"maths":["autodiff jacobian cholesky givens householder reg vc kalman eigen autodiff"],"machine":["wire metal cuda"],"else":["temujin ecg nuclear"]}

def label(x, y, side, txt, off, lh=19):
    L = txt.split("|"); n = len(L)
    if side == "t": X,Y,a = x, y-off-(n-1)*lh, "middle"
    elif side == "b": X,Y,a = x, y+off+13, "middle"
    elif side == "l": X,Y,a = x-off, y+5-(n-1)*lh/2, "end"
    else: X,Y,a = x+off, y+5-(n-1)*lh/2, "start"
    return f'<text x="{X}" y="{Y:.0f}" text-anchor="{a}">' + "".join(f'<tspan x="{X}" dy="{0 if i==0 else lh}">{e(t)}</tspan>' for i,t in enumerate(L)) + "</text>"

def spark(x, y, q):
    k = q*.17
    return f'<path class="spark" d="M{x} {y-q}L{x+k:.1f} {y-k:.1f}L{x+q} {y}L{x+k:.1f} {y+k:.1f}L{x} {y+q}L{x-k:.1f} {y+k:.1f}L{x-q} {y}L{x-k:.1f} {y-k:.1f}Z"/>'
def edges(s, w=1): return "".join('<path class="edge" d="M' + "L".join(f"{STAR[i][0]} {STAR[i][1]}" for i in q.split()) + '"/>' for q in EDGE[s])
mag = lambda p: 9 + 2.0*math.sqrt(p["cited"])*2.1

def atlas():
    g = random.Random(4); o = ""
    for i in range(-3, 12): o += f'<path class="grat" d="M{i*150+100} 860Q{i*110+320} 430 {i*150+100} 0"/>'
    for y in (110, 260, 420, 590, 760): o += f'<path class="grat" d="M0 {y}Q700 {y-70} 1400 {y}"/>'
    dust = ""
    for _ in range(950):
        t = g.random(); x = t*1500-50; y = 800-560*t + g.gauss(0,70)
        if 0<x<1400 and 0<y<860: dust += f'M{x:.0f} {y:.0f}h.01'
    far = "".join(f'M{g.randint(5,1395)} {g.randint(5,855)}h.01' for _ in range(260))
    o += f'<path class="dust" d="{dust}"/><path class="far" d="{far}"/><g class="cites"></g>'
    for s,name,_ in SERIES:
        f,x,y = FIG[s]
        o += f'<g class="con s-{s}">{edges(s)}<text class="fig" x="{x}" y="{y}" {"text-anchor=middle" if s=="risk" else ""}>{f}</text>'
        for p in S(s):
            X,Y,side,t = STAR[p["id"]]; q = mag(p)
            o += f'<a class="node" href="#a-{p["id"]}" data-id="{p["id"]}" data-x="{X}" data-y="{Y}" aria-label="{e(p["title"])}"><circle class="hit" cx="{X}" cy="{Y}" r="26"/><circle class="halo" cx="{X}" cy="{Y}" r="{q*.62:.1f}"/>{spark(X,Y,round(q*1.25,1))}{label(X,Y,side,t,q*1.1+7)}</a>'
        o += "</g>"
    svg = f'<div class="scroll"><div class="stage"><svg viewBox="0 0 1400 860" role="group" aria-label="Star chart of the papers">{o}</svg></div></div>'
    gz = ""
    for s,name,blurb in SERIES:
        pts=[STAR[p["id"]] for p in S(s)]; x0,x1=min(a[0] for a in pts),max(a[0] for a in pts); y0,y1=min(a[1] for a in pts),max(a[1] for a in pts)
        mini = f'<svg class="mini" aria-hidden="true" viewBox="{x0-24} {y0-24} {x1-x0+48} {y1-y0+48}">{edges(s)}' + "".join(spark(STAR[p["id"]][0],STAR[p["id"]][1],15) for p in S(s)) + "</svg>"
        gz += f'<section class="group s-{s}"><header>{mini}<h2>{e(name)}</h2><p>{e(blurb)}</p></header><div class="list">' + "".join(entry(p,"a") for p in S(s)) + "</div></section>"
    return f'''<header class="mast"><h1>A star atlas of ticks, risk and chance</h1><p>Thirty-four papers and an epic poem by Rohan Shiloh Shah, most of the papers in q/KDB+. Each star is one of them and each constellation a series. The bigger the star, the more of the others link to it. Choose one to see what it connects to.</p></header>{svg}<div class="gaz">{gz}</div>'''

# ---------- transit ----------
LINE = { # path of each line, and its terminus bullet position
"exec":"M130 300H1190","weights":"M420 300L540 180H1260","mcmc":"M420 300V560L500 640H1040","maths":"M560 640V680L640 760H1290A70 70 0 0 1 1290 900H690",
"risk":"M620 460H1130Q1190 460 1190 400V300","machine":"M1320 400V580L1260 640H1040","else":"M130 440V760"}
STN = {
"lifecycle":(130,300,"t","Order & Trade|Lifecycle"),"fill":(420,300,"tl","Anatomy|of a Fill"),"sharded":(680,300,"b","Sharded Ticks"),"beyond":(935,300,"t","Beyond 3.x"),"watched":(1190,300,"r","Watched Ticks"),
"motion":(620,180,"t","Weights in Motion"),"errorbars":(820,180,"b","Weights with|Error Bars"),"hidden":(1030,180,"t","Weights with a|Hidden State"),"bayeshidden":(1260,180,"b","Bayesian Weights|with a Hidden State"),
"mh":(420,410,"l","Metropolis–|Hastings"),"gibbs":(420,520,"l","Gibbs Sampling"),"grad":(560,640,"t","Gradients"),"slice":(730,640,"b","Slice & Tempering"),"flow":(880,640,"t","Order-Flow|Models"),"particle":(1040,640,"b","Latent States,|Online"),
"autodiff":(690,760,"b","Automatic|Differentiation"),"jacobian":(840,760,"t","Jacobian"),"cholesky":(980,760,"b","Cholesky"),"householder":(1120,760,"t","Householder"),"givens":(1260,760,"b","Givens|Rotation"),
"eigen":(1220,900,"b","Eigen & SVD"),"kalman":(1050,900,"t","Kalman Filter"),"reg":(870,900,"b","Regularization"),"vc":(690,900,"t","VC Theory"),
"var":(620,460,"t","Market|Risk VaR"),"xva":(745,460,"b","xVA"),"pretrade":(870,460,"t","Pre-Trade|Risk"),"path":(990,460,"b","Path Risk"),"cash":(1110,460,"t","Intraday|Liquidity"),
"wire":(1320,400,"l","Below|the Wire"),"metal":(1320,520,"l","Close to|the Metal"),"cuda":(1190,640,"b","GPU|Compute"),
"temujin":(130,440,"r","Temüjin|& Borte"),"ecg":(130,600,"r","Twelve|Leads"),"nuclear":(130,760,"r","Nuclear Fuel|Bottleneck")}
CHANGE = {"fill","grad","particle","watched"}
def transit():
    o = '<path class="river" d="M250 -20V180Q250 230 285 265L300 280Q330 310 330 360V640Q330 690 295 725L50 1006"/>'
    for s,_,_ in SERIES: o += f'<path class="case" d="{LINE[s]}"/><path class="line s-{s}" d="{LINE[s]}"/>'
    for s,_,_ in SERIES:
        o += f'<g class="s-{s}">'
        for p in S(s):
            x,y,side,t = STN[p["id"]]; ch = p["id"] in CHANGE
            if side == "tl":
                L=t.split("|"); lab=f'<text x="{x-14}" y="{y-40}" text-anchor="end">'+"".join(f'<tspan x="{x-14}" dy="{0 if i==0 else 19}">{q}</tspan>' for i,q in enumerate(L))+"</text>"
            else: lab = label(x,y,side,t,24 if ch else 18)
            o += f'<a class="node{" change" if ch else ""}" href="#t-{p["id"]}" data-id="{p["id"]}" data-x="{x}" data-y="{y}" aria-label="{e(p["title"])}"><circle class="hit" cx="{x}" cy="{y}" r="27"/><circle class="stn" cx="{x}" cy="{y}" r="{14 if ch else 9}"/>{lab}</a>'
        o += "</g>"
    key = "".join(f'<li class="s-{s}"><a href="#line-{s}"><i></i>{e(n)}</a></li>' for s,n,_ in SERIES)
    lines = ""
    for s,name,blurb in SERIES:
        lines += f'<section class="group s-{s}" id="line-{s}"><header><h2>{e(name)}</h2><p>{e(blurb)}</p></header><div class="list">' + "".join(entry(p,"t",'<i class="dot"></i>') for p in S(s)) + "</div></section>"
    return f'''<header class="mast"><h1>Mind the gap between the bid and the ask</h1><p>A network map of thirty-four papers and an epic poem by Rohan Shiloh Shah, most of the papers in q/KDB+. Each line is a series and each station one piece of writing. The large stations are where one series builds on another.</p></header>
<ul class="key">{key}</ul><div class="scroll"><div class="stage"><svg viewBox="0 95 1400 860" role="group" aria-label="Network map of the papers">{o}</svg></div></div><div class="gaz">{lines}</div>'''

# ---------- journal ----------
def plate(p, cls="plate"): return f'<svg class="{cls}" viewBox="0 0 240 160" aria-hidden="true">{motifs.draw(p["id"])}</svg>'
def journal():
    idx = "".join(f'<a class="s-{p["series"]}" href="#j-{p["id"]}" title="{e(p["title"])}" aria-label="{e(p["title"])}">{plate(p)}</a>' for p in PAPERS)
    out = ""
    for s,name,blurb in SERIES:
        ps = S(s)
        out += f'<section class="group n{len(ps)} s-{s}"><header><h2>{e(name)}</h2><p>{e(blurb)}</p></header><div class="list">' + "".join(entry(p,"j",f'<a class="art" href="{p["page"]}" tabindex="-1" aria-hidden="true">{plate(p)}</a>') for p in ps) + "</div></section>"
    return f'''<header class="mast"><h1>Rohan Shiloh Shah, collected papers</h1><p>Thirty-four of them, most in q/KDB+, and one epic poem. Each has its own two-ink drawing. Pick one here, or read on.</p></header><nav class="index" aria-label="Papers by picture">{idx}</nav><div class="gaz">{out}</div>'''

rel = "{" + ",".join(f'"{p["id"]}":{p["rel"]!r}' for p in PAPERS).replace("'", '"') + "}"
page = rd("page.html")
for k,v in {"FONTS":fonts(),"CSS":rd("style.css"),"JS":rd("page.js").replace("__REL__",rel),"ATLAS":atlas(),"TRANSIT":transit(),"JOURNAL":journal()}.items():
    page = page.replace(f"<!--{k}-->", v)
open(f"{ROOT}/index.html","w",encoding="utf8").write(page)
print(len(PAPERS), "entries,", len(page)//1024, "KB")
