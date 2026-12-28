"""A two-ink drawing for each paper. Class a and b are the inks; af/bf fill, as/bs stroke."""
import math, random
W, H = 240, 160
def c(x,y,r,k): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" class="{k}"/>'
def r(x,y,w,h,k,t=""): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" class="{k}" {t}/>'
def l(x1,y1,x2,y2,k,w=3): return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" class="{k}" stroke-width="{w}"/>'
def pl(p,k,w=3,z=""): return '<path d="M'+"L".join(f"{x:.1f} {y:.1f}" for x,y in p)+z+f'" class="{k}" stroke-width="{w}"/>'
def d(s,k,w=3): return f'<path d="{s}" class="{k}" stroke-width="{w}"/>'
def ell(x,y,a,b,t,k,w=3): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" transform="rotate({t} {x} {y})" class="{k}" stroke-width="{w}"/>'
def walk(rg,n,x0,x1,y0,s,rev=0):
    y=y0; o=[]
    for i in range(n):
        o.append((x0+(x1-x0)*i/(n-1),y)); y+=rg.gauss(0,s)+rev*(y0-y)
    return o
def bell(x,m,s): return math.exp(-((x-m)/s)**2/2)

def lifecycle(g): return d("M30 80C60 10 90 10 120 80S180 150 210 80","as",10)+r(12,62,36,36,"bf")+c(120,80,24,"bf")+pl([(210,54),(234,98),(186,98)],"bf",0,"Z")
def fill(g):
    p=[(10,110)]; y=110
    for x in range(30,240,20):
        p.append((x,y)); y=max(28,min(130,y+g.choice([-22,-14,-8,10]))); p.append((x,y))
    return r(10,40,220,70,"bf",'opacity=".45"')+l(10,110,232,110,"bs",4)+pl(p,"as",6)+c(p[-1][0],p[-1][1],13,"af")
def sharded(g):
    o='<path d="M112 14A64 64 0 0 0 112 142Z" class="af"/><path d="M128 20A64 64 0 0 1 128 148Z" class="bf"/>'
    for i in range(6): o+=l(8,34+i*18,96-g.randint(0,24),34+i*18,"bs",4)+l(144+g.randint(0,24),38+i*18,232,38+i*18,"as",4)
    return o
def watched(g): 
    o="".join(r(14+i*22,150-h,14,h,"bf") for i,h in enumerate([16,20,18,26,34,50,72,98,124,140]))
    return o+d("M20 76Q120 -26 220 76Q120 178 20 76Z","as",7)+c(120,76,32,"af")
def var(g):
    o=""
    for i in range(22):
        h=132*bell(i,12,4.6); o+=r(10+i*10,150-h,8,h,"bf" if i<6 else "af")
    return o+l(70,12,70,152,"bs",5)
def xva(g):
    o=""
    for i in range(14): o+=pl([(14+(x-14),80+(y-80)) for x,y in walk(g,30,14,196,80,7)],"as" if i%3 else "bs",2.2)
    return o+c(212,80,22,"bf")+l(196,62,228,98,"as",5)
def pretrade(g):
    o="".join(l(58+i*10,14,58+i*10,146,"as",4) for i in range(13))
    for j,y in enumerate((40,80,120)):
        stop=(j==1)
        o+="".join(c(x,y,8,"bf") for x in ((16,40,118) if stop else (16,40,72,104,136,168,204,226)))
    return o+c(118,80,19,"bs")
def path(g):
    s=[g.gauss(.6,7) for _ in range(48)]; o=""
    def cum(v):
        y=110;q=[]
        for i,x in enumerate(v): q.append((12+i*4.6,max(8,min(152,y)))); y-=x
        return q
    for _ in range(9):
        v=[]; 
        while len(v)<48: k=g.randrange(48); v+=[s[(k+i)%48] for i in range(8)]
        o+=pl(cum(v[:48]),"bs",2.4)
    return o+pl(cum(s),"as",6)
def cash(g):
    p=[(10+i*5.5,84-38*math.sin(i/6.4)*(1.25 if i>20 else .8)-(6 if i<20 else -4)) for i in range(41)]
    neg=[q for q in p if q[1]>=84]
    return pl([(neg[0][0],84)]+neg+[(neg[-1][0],84)],"bf",0,"Z")+l(8,84,232,84,"as",3)+pl(p,"as",6)
def motion(g):
    o=""
    for i in range(8):
        h=g.randint(30,130); o+=r(14+i*27,150-h,18,h,"af")+r(20+i*27,150-max(12,h+g.randint(-28,18)),18,max(12,h-12),"bf")
    return o
def errorbars(g):
    o=l(8,92,232,92,"bs",2)
    for i in range(10):
        x=20+i*22; m=g.randint(52,112); s=g.randint(22,42); o+=l(x,m-s,x,m+s,"bs",4)+l(x-6,m-s,x+6,m-s,"bs",4)+l(x-6,m+s,x+6,m+s,"bs",4)+c(x,m,7,"af")
    return o
def hidden(g):
    o=r(76,10,54,140,"bf")+r(182,10,30,140,"bf"); q=[]
    for i in range(90):
        x=10+i*2.48; s=26 if 76<x<130 or 182<x<212 else 6; q.append((x,80+g.gauss(0,s)))
    return o+pl(q,"as",2.8)
def bayeshidden(g):
    o=""
    for j in range(11):
        a=76+g.gauss(0,9); b=130+g.gauss(0,9); e=182+g.gauss(0,8); o+=r(10,12+j*13,220,9,"af",'opacity=".28"')+r(a,12+j*13,b-a,9,"bf")+r(e,12+j*13,max(6,212+g.gauss(0,6)-e),9,"bf")
    return o
def ridge(k="bs"): return "".join(ell(120,80,a,a*.36,-28,k,3) for a in (104,76,48,22))
def mh(g):
    o=ridge(); x,y=40,132; q=[(x,y)]; rej=""
    while len(q)<17:
        nx,ny=x+g.gauss(5,15),y+g.gauss(-3,13)
        if 12<nx<228 and 12<ny<148 and abs((ny-80)+.53*(nx-120))<34: x,y=nx,ny; q.append((x,y))
        elif 12<nx<228 and 12<ny<148: rej+=c(nx,ny,4,"as")
    return o+rej+pl(q,"as",3.5)+"".join(c(a,b,4.5,"af") for a,b in q)
def gibbs(g):
    q=[(30,126)]; x,y=q[0]
    for i in range(9):
        x+=20; q.append((x,y)); y=80-.53*(x-120)+g.gauss(0,8); q.append((x,y))
    return ridge()+pl(q,"as",5)+"".join(c(a,b,5,"af") for a,b in q[::2])
def grad(g): return ridge()+d("M34 134C10 70 90 110 112 84S170 96 208 30","as",6)+"".join(c(a,b,7,"af") for a,b in((34,134),(112,84),(208,30)))
def slice(g):
    f=lambda x:150-116*bell(x,78,24)-74*bell(x,176,18)
    q=[(x,f(x)) for x in range(10,232,3)]
    o=pl([(10,150)]+q+[(232,150)],"bf",0,"Z")
    for y in (54,78,98,118,136):
        run=[x for x in range(10,232) if f(x)<y]; seg=[]
        for x in run:
            if seg and x-seg[-1][1]==1: seg[-1][1]=x
            else: seg.append([x,x])
        o+="".join(l(a,y,b,y,"as",5) for a,b in seg)
    return o
def flow(g):
    o=l(8,80,232,80,"as",2)
    for i in range(20):
        h=g.randint(12,62); up=g.random()<.55
        if i in(6,13,17): o+=r(12+i*11,80-h if up else 80,7,h,"bs",'stroke-width="2"')
        else: o+=r(12+i*11,80-h if up else 80,7,h,"af" if up else "bf")
    return o
def particle(g):
    o="";m=[]
    for i in range(12):
        x=16+i*19; y=80+34*math.sin(i/1.9); m.append((x,y))
        for _ in range(12):
            z=g.gauss(0,17); o+=c(x+g.gauss(0,3),max(6,min(154,y+z)),1.4+5*bell(z,0,12),"bf")
    return o+pl(m,"as",5)
def autodiff(g):
    A=[(30,34),(30,80),(30,126)];B=[(110,52),(110,108)];C=[(204,80)]
    o="".join(l(*a,*b,"as",4) for a in A for b in B)+"".join(l(*b,*C[0],"as",4) for b in B)
    o+=d("M204 80C170 170 70 176 30 126","bs",6)+d("M204 80C170 -14 70 -18 30 34","bs",6)
    return o+"".join(c(x,y,13,"af") for x,y in A+B)+c(204,80,20,"bf")
def cholesky(g): return "".join(r(48+j*24,10+i*24,20,20,"bf" if i==j else("af" if j<i else "bs"),'' if j<=i else 'opacity=".35" stroke-width="2"') for i in range(6) for j in range(6))
def givens(g): return r(70,30,100,100,"bf")+'<g transform="rotate(-24 120 80)">'+r(70,30,100,100,"as",'stroke-width="6"')+l(120,80,196,80,"as",6)+'</g>'+l(120,80,204,80,"bs",4)+c(120,80,8,"af")
def reg(g): return "".join(ell(158,56,a,a*.42,-34,"as",4) for a in(74,52,30,10))+c(74,104,42,"bf")+c(108,79,8,"af")
def vc(g):
    o=""
    for k in range(8):
        x=36+(k%4)*56; y=44+(k//4)*74
        t=[(x,y-16),(x-16,y+12),(x+16,y+12)]
        o+="".join(c(a,b,8,"af") if k>>i&1 else f'<circle cx="{a}" cy="{b}" r="7" class="bs" stroke-width="3"/>' for i,(a,b) in enumerate(t))
    return o
def jacobian(g):
    o=pl([(70,154),(104,6)],"as",8)+pl([(170,154),(136,6)],"as",8)
    for i in range(6):
        y=136-i*23; w=(154-y)*34/148; o+=l(70+w,y,170-w,y,"bs",7)
    return o
def householder(g): return pl([(24,140),(96,24),(112,140)],"af",0,"Z")+pl([(216,140),(144,24),(128,140)],"bf",0,"Z")+l(120,6,120,154,"as",4)
def eigen(g):
    o=""; a=math.radians(-28)
    for _ in range(120):
        u,v=g.gauss(0,42),g.gauss(0,13); x,y=120+u*math.cos(a)-v*math.sin(a),80+u*math.sin(a)+v*math.cos(a)
        if 6<x<234 and 6<y<154: o+=c(x,y,4,"bf")
    X,Y=math.cos(a),math.sin(a)
    return o+l(120-88*X,80-88*Y,120+88*X,80+88*Y,"as",6)+l(120+34*Y,80-34*X,120-34*Y,80+34*X,"as",6)
def kalman(g): return pl([(14,140),(110,140),(110,68)],"af",0,"Z")+pl([(126,140),(230,140),(126,62)],"bf",0,"Z")+l(126,140,163.4,90.1,"as",6)
def wire(g):
    o=r(66,12,108,84,"bf")+pl([(8,30),(84,30),(84,78),(104,78),(104,30),(124,30),(124,78),(144,78),(144,30),(232,30)],"as",3)
    return o+l(8,128,232,128,"as",8)+"".join(r(x,115,26,26,"bf") for x in (20,62,104,146,188))
def metal(g):
    o="".join(r(120-s*1.45,80-s,s*2.9,s*2,"as" if i%2 else "bs",'stroke-width="6"') for i,s in enumerate((72,58,44,30)))
    return o+r(96,66,20,28,"af")+r(124,66,20,28,"bf")
def beyond(g):
    o=d("M52 16C22 40 22 120 52 144M188 16C218 40 218 120 188 144","as",9)+d("M88 26H70V134H88M152 26H170V134H152","bs",9)
    return o+c(120,62,10,"af")+c(120,100,10,"bf")
def cuda(g):
    o="".join(r(116+i*12,20+j*12,9,9,"bf" if g.random()<.4 else "af") for i in range(10) for j in range(10))
    return o+c(34,80,22,"bf")+d("M56 80C76 80 78 100 92 90S104 78 116 78","as",5)
def ecg(g):
    o="".join(l(x,6,x,154,"bs",1) for x in range(10,240,20))+"".join(l(6,y,234,y,"bs",1) for y in range(10,160,20))
    p=[(6,92)]
    for b in (0,78,156): p+=[(b+14,92),(b+22,82),(b+30,92),(b+36,100),(b+43,22),(b+50,122),(b+56,92),(b+66,74),(b+76,92)]
    return o+pl(p,"as",5)
def nuclear(g):
    o=d("M10 20C90 20 100 72 150 72H232M10 140C90 140 100 88 150 88H232","as",6)
    for _ in range(34):
        x=g.uniform(12,84); o+=c(x,80+g.uniform(-1,1)*(50-x*.3),5,"bf")
    return o+"".join(c(x,80,5,"bf") for x in(118,160,200))
def temujin(g):
    return (c(62,46,26,"bf")+'<path d="M190 22A26 26 0 1 0 204 66A21 21 0 1 1 190 22Z" class="bf"/>'
      +'<path d="M4 154V122Q60 96 120 118T236 108V154Z" class="bf"/>'
      +pl([(82,132),(82,100),(158,100),(158,132)],"af",0,"Z")+'<path d="M76 100Q88 72 114 66H126Q152 72 164 100Z" class="as" stroke-width="5"/>'+r(111,108,18,24,"bf")+l(120,66,120,54,"as",5))
def draw(i): return globals()[i](random.Random(i+"7"))
