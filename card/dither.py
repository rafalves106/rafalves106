import math, random
B=[[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]]
def path(W,H,cell,ox,oy,f,gamma=1.0,noise=0.06,seed=1):
    r=random.Random(seed); out=[]; last=None
    for j in range(H):
        row=[]
        for i in range(W):
            v=f(i/W,j/H)
            if v is None: row.append(False); continue
            v=max(0,min(1,v))**gamma+(r.random()-.5)*noise
            row.append(v>(B[j%8][i%8]+.5)/64)
        i=0
        while i<W:
            if row[i]:
                s=i
                while i<W and row[i]: i+=1
                X,Y=round(ox+s*cell,2),round(oy+j*cell,2); w_=round((i-s)*cell,2)
                if last is None: out.append(f'M{X:g} {Y:g}')
                else: out.append(f'm{round(X-last[0],2):g} {round(Y-last[1],2):g}')
                out.append(f'h{w_:g}v{cell:g}h-{w_:g}z'); last=(X,Y)
            else: i+=1
    return ''.join(out)

def eye(u,v):
    cx,cy=.52,.60
    n=math.sin(u*37+v*11)*math.sin(v*29-u*7)
    s=1-((u-cx)/.5)**2
    tilt=-.10*(u-cx)
    base=.30+.55*(1-v)*.8+.25*(1-u)*.5+.05*n
    # eyebrow
    by=.20+.10*((u-.45)**2)*2.2-.12*(u-.5)
    if abs(v-by)<.075+.03*math.sin(u*5): return .03
    if s>0:
        top=cy-.19*s**.75+tilt; bot=cy+.075*s**1.1+tilt*.3
        if top<=v<=bot:
            ir=math.hypot((u-(cx+.02))*1.0,(v-(cy-.015)))
            if ir<.165:
                if ir<.062: val=.02
                else:
                    a=math.atan2(v-cy,u-cx)
                    val=.22+.42*(.5+.5*math.sin(a*14+ir*60))*(ir/.165)**.4
                    if ir>.145: val=.08
                if math.hypot(u-(cx-.045),v-(cy-.06))<.022: val=1
                val*=min(1,(v-top)/.07+.2)
                return val
            sh=min(1,min(v-top,bot-v)/.05)
            return .88*(.4+.6*sh)
        d=top-v
        if -.03<d<=0: return None
        if 0<d<.035: return .0
        if 0<d<.075 and math.sin(u*95)>.2: return .0
        if .035<d<.15: return .62+.2*n
        if .15<=d<.19: return .12
        db=v-bot
        if 0<db<.022: return .04
    d=cy-.19*max(s,0)**.75+tilt-v if s>0 else 1
    val=base-(.25 if (s>0 and 0<d<.3) else 0)
    # vignette
    val*=1-.45*max(0,(u-.55))*1.2
    return val
def finger(u,v):
    x=(u-.5)*2; y=(v-.5)*2
    e=x*x/.80+y*y/.98
    if e>1+.07*math.sin(math.atan2(y,x)*9+x*5): return None
    r=math.hypot(x*1.0,y*.82); th=math.atan2(y,x)
    ph=r*15+1.6*math.sin(th*2+r*3)*r+0.9*math.sin(th*3)*r*r-1.2*math.exp(-((x+.15)**2+(y-.32)**2)*14)
    ridge=.5+.5*math.sin(ph*math.pi*1.6)
    fade=1-.5*max(0,e-.7)
    return ridge*fade*(.9+.2*math.sin(u*40+v*22))
def figure(u,v):
    L=.95-.35*u
    hx,hy=.5,.30
    face=((u-hx)/.135)**2+((v-.37)/.15)**2
    hood=((u-hx)/.27)**2+((v-hy)/.29)**2
    sh=0
    hw=.2+max(0,v-.52)*1.0
    shoulders=v>.58 and abs(u-.5)<min(hw,.5)
    if hood<1 or shoulders:
        if face<1:
            for ex in (.43,.57):
                if math.hypot(u-ex,v-.355)<.022: return 1
            return .04+.05*face
        fold=.5+.5*math.sin((u*14+v*6)+2*math.sin(v*9))
        val=.30+.45*(1-u)*(0.6+0.4*fold)+.15*(1-hood if hood<1 else 0)
        if hood>.82 and hood<1: val+=.35*(1-u)
        return val*(1-.3*max(0,v-.8))
    return None

# ---------- v2: eye ----------
def _ss(a,b,x):
    t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
_CX,_CY,_HW=.52,.56,.44
def _top(u):
    x=(u-(_CX-_HW))/(2*_HW)
    if x<=0 or x>=1: return None
    return _CY-.21*math.sin(math.pi*x)**.85-.07*x
def _bot(u):
    x=(u-(_CX-_HW))/(2*_HW)
    if x<=0 or x>=1: return None
    return _CY+.095*math.sin(math.pi*x)**1.15+.02*x
_LASH=[]
_r=random.Random(11)
for k in range(46):
    x=.06+k*(.94-.06)/45
    u=(_CX-_HW)+x*2*_HW; t=_top(u)
    if t is None: continue
    ang=-1.25+x*0.75+_r.uniform(-.12,.12)   # fan outward to the right
    L=.07+.05*math.sin(math.pi*x)+_r.uniform(0,.03)
    # curved lash as 3-segment polyline
    pts=[(u,t)]
    for s in (1,2,3):
        a=ang+s*.18*(1 if x>.35 else .4)
        pts.append((pts[-1][0]+math.cos(a)*L/3*(.9 if x>.3 else .6), pts[-1][1]+math.sin(a)*L/3))
    _LASH.append(pts)
def _dseg(px,py,ax,ay,bx,by):
    dx,dy=bx-ax,by-ay; l=dx*dx+dy*dy or 1e-9
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/l)); return math.hypot(px-ax-t*dx,py-ay-t*dy)
def eye2(u,v):
    n=math.sin(u*37+v*11)*math.sin(v*29-u*7)
    t=_top(u); b=_bot(u)
    # lashes
    if t is not None and v<t+.01:
        for pts in _LASH:
            if abs(pts[0][0]-u)>.12: continue
            w=.0075
            for i in range(3):
                if _dseg(u,v,*pts[i],*pts[i+1])<w*(1-i*.2): return 0.0
    # skin base: light from top-left, darker to bottom-right
    base=.78-.30*v*v-.18*u+.04*n
    base*=_ss(0,.30,u)*.75+.25                        # dissolve left
    nose=_ss(.0,.16,u)
    ref=(t if t is not None else _CY-.12)
    if t is not None and t<=v<=b:
        x=(u-(_CX-_HW))/(2*_HW)
        sc=.92*(.55+.45*_ss(0,.09,v-t))*(.6+.4*_ss(0,.12,min(x,1-x)))
        if x<.10: sc=.65+.2*n                           # tear duct
        ix,iy=_CX+.04,_CY-.015; R=.185
        r=math.hypot(u-ix,v-iy)
        if r<R:
            a=math.atan2(v-iy,u-ix)
            fib=.5+.5*math.sin(a*46+3*math.sin(a*7+r*40)+r*30)
            val=.26+.34*fib*(.4+r/R)
            val+=.28*math.exp(-((r-.088)/.014)**2)       # collarette
            if r>.158: val=val*.3+.04                     # limbus
            if r<.068: val=.0                             # pupil
            val*=.35+.65*_ss(0,.10,v-t)                   # lid shadow
            if math.hypot(u-(ix-.075),v-(iy-.075))<.03: val=1.0
            elif math.hypot(u-(ix+.06),v-(iy+.07))<.014: val=.9
            return val
        if b-v<.012: return 1.0                           # waterline
        return sc
    # outside the almond
    if t is not None:
        d=t-v
        if d>0:
            if d<.028: return 0.0                          # lash line
            if d<.15: return .38+.50*_ss(.028,.11,d)-.18*_ss(.12,.15,d)+.06*n  # lid, soft crease shadow
            if d<.19: return .10+.2*(d-.15)/.04            # crease
            if d<.27: return .90                           # brow bone highlight
            if d<.41:                                       # eyebrow hair
                hair=.5+.5*math.sin(u*130-d*40+n*3)
                return .05+.30*hair*(1.0 if d<.37 else (.41-d)/.04*-1+2)*.5
            return base+.05
        if b is not None and v>b:
            db=v-b
            if db<.014: return 0.0
            if db<.04: return .80
            if db<.10: return .35+.4*_ss(.04,.10,db)
    return base*(.62+.38*nose)

# ---------- v2: full body ----------
def _cap(px,py,A,B,ra,rb):
    ax,ay=A; bx,by=B; dx,dy=bx-ax,by-ay; l2=dx*dx+dy*dy
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/l2)); cx,cy=ax+t*dx,ay+t*dy
    r=ra+(rb-ra)*t; d=math.hypot(px-cx,py-cy)
    if d>r: return None
    L=math.sqrt(l2); perp=(dy/L,-dx/L)
    s=((px-cx)*perp[0]+(py-cy)*perp[1])/r
    return s,perp
def _shade(s,perp,fold=0,px=0,py=0):
    s=max(-1,min(1,s)); z=math.sqrt(1-s*s)
    nx,ny=perp[0]*s,perp[1]*s
    dot=nx*-.55+ny*-.45+z*.7
    lum=.10+.78*max(0,dot)
    lum+=.45*_ss(.72,1,nx)           # rim light on the right edge
    if fold: lum*=1-.22*(.5+.5*math.sin(py*.55+px*.25+2*math.sin(py*.2)))
    return lum
_BODY=[ # drawn back to front: (A,B,ra,rb,fold)
 ((60,112),(57,203),9.5,5.5,1),((77,112),(80,203),9.5,5.5,1),
 ((57,205),(46,207),3.8,3.2,0),((80,205),(91,207),3.8,3.2,0),
 ((68,50),(68,116),25,17.5,1),
 ((68,40),(68,56),19,24,1),
 ((45,55),(31,90),8.5,6.8,1),((91,55),(105,90),8.5,6.8,1),
 ((31,90),(24,122),6.8,5.2,1),((105,90),(112,122),6.8,5.2,1),
 ((24,125),(24,127),5.2,5,1),((112,125),(112,127),5.2,5,1),
]
def figure2(u,v):
    px,py=u*136,v*214
    # head / hood sphere
    hx,hy,rx,ry=68,30,19.5,23
    e=((px-hx)/rx)**2+((py-hy)/ry)**2
    res=None
    for A,B,ra,rb,fold in _BODY:
        c=_cap(px,py,A,B,ra,rb)
        if c: res=_shade(c[0],c[1],fold,px,py)
    # hoodie details (on torso)
    if res is not None and 60<py<116 and abs(px-68)<26:
        if abs(px-68)<.9 and py>56: res=.04                       # zipper
        if abs(py-95)<.9 and abs(px-68)<15: res=.04              # pocket top
        if abs(py-97-abs(px-68)*.0)<.0: pass
        if 94<py<112 and abs(abs(px-68)-15)<.9: res=.04
    if e<1:
        z=math.sqrt(1-e)
        nx,ny=(px-hx)/rx,(py-hy)/ry
        dot=nx*-.55+ny*-.45+z*.7
        res=.10+.80*max(0,dot)+.45*_ss(.7,1,nx)
        face=((px-68)/9.5)**2+((py-33)/12)**2
        if face<1:
            res=.03+.04*face
            for ex in (63.5,72.5):
                if math.hypot(px-ex,py-30)<2.2: res=1.0
            if abs(py-30)<.6 and 60<px<76: res=max(res,.5)       # visor glow line
    if res is None:
        sh=((px-68)/42)**2+((py-209)/5)**2
        if sh<1: return .30*(1-sh)
        return None
    return res
