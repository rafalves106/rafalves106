import math, random, os, json, datetime, urllib.request
import dither as D
HERE=os.path.dirname(os.path.abspath(__file__))
USER='rafalves106'
def fetch_stats():
    try:
        req=urllib.request.Request(f'https://api.github.com/users/{USER}',headers={'User-Agent':'cyber-card'})
        tok=os.environ.get('GITHUB_TOKEN')
        if tok: req.add_header('Authorization',f'Bearer {tok}')
        d=json.load(urllib.request.urlopen(req,timeout=10))
        return d['public_repos'],int(d['created_at'][:4])
    except Exception:
        return 60,2023
REPOS,SINCE=fetch_stats(); YEARS=max(0,datetime.date.today().year-SINCE)
random.seed(7)
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
_F=TTFont(os.path.join(HERE,'VT323.ttf')); _GS=_F.getGlyphSet(); _CM=_F.getBestCmap()
_bp=BoundsPen(_GS); _GS[_CM[ord('H')]].draw(_bp); _CAPH=_bp.bounds[3]
GL={}
def TXT(x,y,s,cap=15,anchor='start',track=1.6,fill=None,sw=.3,extra='',inner=''):
    fill=fill or C
    sc=cap/_CAPH
    adv=[_GS[_CM[ord(c)]].width+track/sc for c in s]
    total=(sum(adv)-track/sc)*sc
    x0=x-(total if anchor=='end' else total/2 if anchor=='middle' else 0)
    uses=[]; xu=0
    for c,w in zip(s,adv):
        if c!=' ':
            gid=f'g{ord(c)}'
            if gid not in GL:
                pen=SVGPathPen(_GS,ntos=lambda v:f'{v:g}'); _GS[_CM[ord(c)]].draw(pen); GL[gid]=pen.getCommands()
            uses.append(f'<use href="#{gid}" x="{xu:.0f}"/>')
        xu+=w
    return f'<g {extra}>{inner}<g transform="translate({x0:.1f} {y}) scale({sc:.4f} {-sc:.4f})" fill="{fill}" stroke="{fill}" stroke-width="{sw/sc:.0f}">{"".join(uses)}</g></g>'

C="#b8b2ff"
o=[]
a=o.append
a(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 520" width="1280" height="520" font-family="'Courier New',Courier,monospace" font-weight="bold">
<title>SUBJECT R-106</title>
<defs>
<filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="fx" x="-3%" y="-3%" width="106%" height="106%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="0.002 0.45" numOctaves="1" seed="2" result="nz"><animate attributeName="seed" values="1;2;3;4;5;6;7;8" dur="0.8s" repeatCount="indefinite" calcMode="discrete"/></feTurbulence>
<feDisplacementMap in="SourceGraphic" in2="nz" scale="0" xChannelSelector="R" yChannelSelector="A" result="d"><animate attributeName="scale" values="0;0;0;0;0;0;0;0;26;0;0;0;0;0;0;0;0;0;0;0;12;0;0;0;0;0;0;0" dur="6s" repeatCount="indefinite" calcMode="discrete"/></feDisplacementMap>
<feColorMatrix in="d" type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="r"/>
<feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 1 0" result="gb"/>
<feOffset in="r" dx="-1" dy="0" result="ro"><animate attributeName="dx" values="-1;-1;-1;-1;-9;-1;-1;-1;-1;-1;-1;-1;-6;-1;-1" dur="3s" repeatCount="indefinite" calcMode="discrete"/></feOffset>
<feOffset in="gb" dx="1" dy="0" result="gbo"><animate attributeName="dx" values="1;1;1;1;9;1;1;1;1;1;1;1;6;1;1" dur="3s" repeatCount="indefinite" calcMode="discrete"/></feOffset>
<feComposite in="ro" in2="gbo" operator="arithmetic" k1="0" k2="1" k3="1" k4="0"/>
</filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0.72  0 0 0 0 0.70  0 0 0 0 1  0 0 0 9 -4.3"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.6" fill="#000" opacity=".28"/></pattern>
<pattern id="dots" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="2" height="2" fill="{C}"/><rect x="2" y="2" width="2" height="2" fill="{C}"/></pattern>
<pattern id="grid" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" stroke="{C}" stroke-width=".6" opacity=".45"/></pattern>
<clipPath id="g1"><rect x="73" y="250" width="280" height="22"><animate attributeName="y" values="250;380;300;250" dur="3.7s" repeatCount="indefinite"/></rect></clipPath>
<clipPath id="g2"><rect x="72" y="700" width="136" height="14"><animate attributeName="y" values="700;780;730;700" dur="2.9s" repeatCount="indefinite"/></rect></clipPath>
<clipPath id="fpclip"><rect x="76" y="470" width="128" height="14"><animate attributeName="y" values="480;596;480" dur="3.2s" repeatCount="indefinite"/></rect></clipPath>
<clipPath id="pcb"><rect x="388" y="131" width="278" height="313"/></clipPath>
<clipPath id="eyeclip"><rect x="73" y="167" width="280" height="278"/></clipPath>
<clipPath id="figclip"><rect x="72" y="636" width="136" height="214"/></clipPath>
<clipPath id="graphclip"><rect x="36" y="448" width="784" height="44"/></clipPath>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C}" stop-opacity="0"/><stop offset="1" stop-color="{C}" stop-opacity=".55"/></linearGradient>
</defs>
<style>
.t{{fill:{C};font-size:22px;letter-spacing:1px}}
.s{{fill:{C};font-size:11px;letter-spacing:1px}}
.ln{{fill:none;stroke:{C};stroke-width:1.6}}
.th{{fill:none;stroke:{C};stroke-width:1}}
.flick{{animation:fl 5s infinite steps(1)}}
@keyframes fl{{0%,100%{{opacity:1}}41%{{opacity:1}}42%{{opacity:.72}}43%{{opacity:1}}77%{{opacity:.85}}78%{{opacity:1}}}}
.blink{{animation:bl 1s infinite steps(1)}}
@keyframes bl{{50%{{opacity:0}}}}
.pulse{{stroke-dasharray:10 150;animation:pu 2.4s linear infinite}}
@keyframes pu{{to{{stroke-dashoffset:-160}}}}
.star{{animation:st 2.4s ease-in-out infinite}}
@keyframes st{{50%{{opacity:.25}}}}
.fp{{stroke-dasharray:3 2;animation:fpd 6s linear infinite}}
@keyframes fpd{{to{{stroke-dashoffset:-50}}}}
</style>
<rect width="1280" height="520" fill="#05040d"/>
<g filter="url(#fx)"><g class="flick" filter="url(#glow)" fill="none">''')

# frame & header
a(f'<rect x="20" y="20" width="1240" height="480" class="th"/>')
a(f'<line x1="20" y1="62" x2="1260" y2="62" class="th"/><line x1="20" y1="440" x2="1260" y2="440" class="th"/><line x1="340" y1="62" x2="340" y2="440" class="th"/><line x1="660" y1="62" x2="660" y2="440" class="th"/><line x1="830" y1="62" x2="830" y2="440" class="th"/><line x1="660" y1="212" x2="830" y2="212" class="th"/>')
for x,y in [(20,62),(340,62),(660,62),(830,62),(1260,62),(20,440),(340,440),(660,440),(830,440),(1260,440),(660,212),(830,212)]:
    a(f'<circle cx="{x}" cy="{y}" r="3" fill="{C}"/>')
a(TXT(36,52,'SUBJECT R-106',cap=21,track=2))
a(TXT(330,50,'PERSONNEL FILE  //  CLEARANCE: LEVEL 3  //  CLASSIFIED',cap=11,track=2,sw=.4))
a(f'<circle cx="1112" cy="41" r="3.5" fill="{C}" class="blink"/>')
a(TXT(1196,47,'ONLINE',cap=12,anchor='end',track=1.6,sw=.5))
a(f'<rect x="1208" y="32" width="34" height="18" rx="3" class="ln"/><rect x="1212" y="36" width="20" height="10" fill="{C}"><animate attributeName="width" values="4;20;20" keyTimes="0;.7;1" dur="3s" repeatCount="indefinite"/></rect><rect x="1242" y="37" width="4" height="8" fill="{C}"/>')
a(TXT(40,424,'OPTIC FEED  //  0x4F',cap=9,track=1.6,sw=.4))
a(TXT(360,428,'MAINBOARD  //  REV 3.1',cap=9,track=1.6,sw=.4))

# eye
a('<g transform="translate(-49 -49)">')
a(f'<rect x="73" y="167" width="280" height="278" fill="#0b0a1c"/>')
EP=D.path(140,139,2,73,167,D.eye2,gamma=1.25,noise=.10,seed=2)
a(f'<defs><path id="ep" d="{EP}"/></defs><use href="#ep" fill="{C}"/>')
a(f'<use href="#ep" fill="{C}" clip-path="url(#g1)"><animateTransform attributeName="transform" type="translate" values="0 0;10 0;-6 0;0 0;0 0" keyTimes="0;.02;.04;.06;1" dur="3.7s" repeatCount="indefinite"/></use>')
a(f'<rect x="73" y="167" width="280" height="3" fill="#fff" opacity=".6"><animate attributeName="y" values="167;442;167" dur="5s" repeatCount="indefinite"/></rect>')
for i,cx in enumerate((290,314,338)):
    a(f'<circle cx="{cx}" cy="141" r="9" class="ln"/><circle cx="{cx}" cy="141" r="3" fill="{C}"/>')
a('</g>')
# pcb
a('<g transform="translate(-27 -37)">')
# circuit panel
a(f'<rect x="387" y="130" width="280" height="315" class="th"/>')
a('<g clip-path="url(#pcb)">')
rnd=random.Random(5); T=.414
def bundle(o,ex,ey,n,sp,L1,D,t,L2,delay):
    for i in range(n):
        st1=((n-1-i) if t>0 else i)*T*sp; st2=(i if t>0 else (n-1-i))*T*sp
        y=i*sp
        pts=[(0,y),(L1+st1,y)]
        dx=D+st2-st1
        pts.append((L1+st1+dx,y+t*dx))
        pts.append((L1+st1+dx+L2,y+t*dx))
        g=[(o[0]+x*ex[0]+yy*ey[0],o[1]+x*ex[1]+yy*ey[1]) for x,yy in pts]
        d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in g)
        a(f'<path d="{d}" class="th"/>')
        if i%2==0: a(f'<path d="{d}" class="ln pulse" style="animation-delay:-{rnd.uniform(0,2.4):.2f}s"/>')
        ex_,ey_=g[-1]
        a(f'<circle cx="{ex_:.1f}" cy="{ey_:.1f}" r="2.4" class="th" fill="#05040d"/><circle cx="{ex_:.1f}" cy="{ey_:.1f}" r=".9" fill="{C}"/>')
H=(1,0); V=(0,1)
bundle((430,213),(-1,0),V,8,5,6,16,-1,8,0)
bundle((430,262),(-1,0),V,8,5,6,16,1,8,0)
bundle((440,205),(0,-1),H,6,5,8,14,-1,18,0)
bundle((550,213),H,V,10,5,10,30,-1,42,0)
bundle((550,270),H,V,8,5,10,24,1,62,0)
bundle((448,325),(0,1),H,8,5,10,18,-1,14,0)
bundle((512,325),(0,1),H,6,5,8,18,1,22,0)
# top IC
a(f'<rect x="486" y="136" width="92" height="38" fill="#05040d" class="ln"/>')
for k in range(9): a(f'<line x1="{493+k*10}" y1="174" x2="{493+k*10}" y2="180" class="th"/>')
# chip QFP
a(f'<rect x="430" y="205" width="120" height="120" fill="#05040d" class="ln"/>')
for k in range(13):
    p=438+k*8.6
    a(f'<line x1="{p:.1f}" y1="198" x2="{p:.1f}" y2="205" class="th"/><line x1="{p:.1f}" y1="325" x2="{p:.1f}" y2="332" class="th"/><line x1="423" y1="{p+ -438+212:.1f}" x2="430" y2="{p+ -438+212:.1f}" class="th"/><line x1="550" y1="{p-438+212:.1f}" x2="557" y2="{p-438+212:.1f}" class="th"/>')
a(f'<rect x="442" y="217" width="96" height="96" class="th"/><circle cx="450" cy="225" r="2" fill="{C}"/>')
a(f'<path transform="translate(490 265) scale(1.45) translate(-512 -272)" d="M485 285 L512 250 H540 L513 285Z M490 295 H525 M489 290 L522 290" class="ln"/>')
a(f'<rect x="466" y="241" width="48" height="48" class="th" opacity=".35"><animate attributeName="opacity" values=".15;.7;.15" dur="2s" repeatCount="indefinite"/></rect>')
# pin header
a(f'<rect x="604" y="170" width="30" height="86" class="th"/>')
for r in range(10):
    for c in range(3): a(f'<circle cx="{612+c*9}" cy="{178+r*8}" r="2" class="th"/><circle cx="{612+c*9}" cy="{178+r*8}" r=".7" fill="{C}"/>')
# resistor arrays
for (x0,y0,nx,ny) in [(560,340,6,2),(580,368,5,2),(398,388,3,3),(600,300,4,1)]:
    for i in range(nx):
        for j in range(ny): a(f'<rect x="{x0+i*9}" y="{y0+j*12}" width="6" height="9" class="th"/>')
# bottom IC + BGA
a(f'<rect x="446" y="392" width="100" height="44" fill="#05040d" class="ln"/>')
for k in range(11): a(f'<line x1="{452+k*9}" y1="436" x2="{452+k*9}" y2="442" class="th"/>')
for i in range(8):
    for j in range(4): a(f'<circle cx="{570+i*10}" cy="{405+j*10}" r="2" class="th"/>')
a('</g>')
a('</g>')
# fp
a('<g transform="translate(605 -403)">')
# fingerprint
a(f'<path d="M66 480 V472 H74 M214 480 V472 H206 M66 600 V608 H74 M214 600 V608 H206" class="ln"/>')
FP=D.path(60,70,2,80,470,D.finger,gamma=1.1,noise=.03,seed=3)
a(f'<defs><path id="fp" d="{FP}"/></defs><use href="#fp" fill="{C}" opacity=".55"/>')
a(f'<g clip-path="url(#fpclip)"><use href="#fp" fill="#fff"/></g>')
a(f'<rect x="76" y="486" width="128" height="2" fill="#fff"><animate attributeName="y" values="486;604;486" dur="3.2s" repeatCount="indefinite"/></rect>')
a('</g>')
# sil
a('<g transform="translate(605 -417)">')
# silhouette
a(f'<rect x="72" y="636" width="136" height="214" class="th"/>')
FG=D.path(91,143,1.5,72,636,D.figure2,gamma=.8,noise=.05,seed=4)
a(f'<defs><path id="fg" d="{FG}"/></defs><use href="#fg" fill="{C}"/>')
a(f'<use href="#fg" fill="{C}" clip-path="url(#g2)"><animateTransform attributeName="transform" type="translate" values="0 0;-8 0;5 0;0 0;0 0" keyTimes="0;.03;.06;.09;1" dur="2.9s" repeatCount="indefinite"/></use>')
a(f'<rect x="72" y="636" width="136" height="20" fill="url(#beam)"><animate attributeName="y" values="636;830;636" dur="4s" repeatCount="indefinite"/></rect>')
a('</g>')

# table
RH=54; TY=62
rows=[("NAME","RAFAEL.ALVES"),("INCEPT DATE","24/11/2023"),("FUNCTION","CS STUDENT"),("MENTAL STATE","*"),("LAST SEEN","BELO HORIZONTE"),("THREAT ASSESSMENT",None),("SPECIAL SKILLS",None)]
XL,XR=844,1246
for i,(k,v) in enumerate(rows):
    y=TY+i*RH
    if i: a(f'<line x1="830" y1="{y}" x2="1260" y2="{y}" class="th"/>')
    a(TXT(XL,y+33,k,cap=16))
    if v=='*':
        for n_,ph in enumerate(("COMPILING","DEBUGGING","CAFFEINATED")):
            vals=';'.join('1' if m_==n_ else '0' for m_ in range(3))
            a(TXT(XR,y+33,ph,cap=16,anchor='end',extra='opacity="0"',inner=f'<animate attributeName="opacity" values="{vals}" keyTimes="0;.3333;.6667" calcMode="discrete" dur="9s" repeatCount="indefinite"/>'))
    elif v: a(TXT(XR,y+33,v,cap=16,anchor='end'))
def starpts(R,r,n=5):
    return [((R if k%2==0 else r)*math.sin(k*math.pi/n),-(R if k%2==0 else r)*math.cos(k*math.pi/n)) for k in range(2*n)]
SP=starpts(12,4.8)
shades=["#ffffff","#d9d5ff","#9d96f0","#6e67c9","#4a449a"]
for j in range(5):
    cx=1106+j*28; cy=TY+5*RH+RH/2
    spin=f'<animateTransform attributeName="transform" type="scale" values="1 1;.25 1;1 1;-.25 1;1 1" dur="4.8s" begin="-{j*1.2}s" repeatCount="indefinite"/>' if j<4 else ''
    a(f'<g transform="translate({cx} {cy})" opacity="{1 if j<4 else .28}"><g>{spin}')
    a('<polygon points="'+' '.join(f'{x+3:.1f},{y+3:.1f}' for x,y in SP)+'" fill="#38337a" opacity=".9"/>')
    for k in range(10):
        p1=SP[k]; p2=SP[(k+1)%10]
        ang=math.atan2((p1[1]+p2[1])/2,(p1[0]+p2[0])/2)
        sh=shades[int(((math.cos(ang+2.4)+1)/2)*4.99)]
        a(f'<polygon points="0,0 {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{sh}" stroke="{sh}" stroke-width=".4"/>')
    a('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in SP)+f'" fill="none" stroke="#fff" stroke-width=".8" opacity=".8"/></g></g>')
TAGS=("LINUX","PYTHON","WEBSEC")
ws=[len(u)*7+8 for u in TAGS]; y=TY+6*RH+(RH-20)/2
x=XR-26-8-sum(ws)-8*(len(TAGS)-1)
for t,w in zip(TAGS,ws):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="20" class="th"/>{TXT(x+w/2,y+15,t,cap=9,anchor="middle",track=1,sw=.5)}')
    x+=w+8
a(f'<rect x="{XR-26}" y="{y}" width="26" height="20" class="th"/>{TXT(XR-21,y+14,">",cap=9,track=1,sw=.5)}<rect x="{XR-8}" y="{y+14}" width="7" height="2" fill="{C}" class="blink"/>')
# graph strip
a(f'<rect x="36" y="448" width="784" height="44" class="th"/><rect x="36" y="448" width="784" height="44" fill="url(#grid)"/><g clip-path="url(#graphclip)">')
def sine(amp,per,ph,w=1600):
    pts=[f'{x},{470+amp*math.sin((x/per)*2*math.pi+ph):.1f}' for x in range(0,w+1,6)]
    return 'M'+' L'.join(pts)
a(f'<path d="{sine(15,150,0)}" class="ln" transform="translate(36 0)"><animateTransform attributeName="transform" type="translate" from="36 0" to="-114 0" dur="5s" repeatCount="indefinite"/></path>')
a(f'<path d="{sine(10,100,1.5)}" class="th" opacity=".8" transform="translate(36 0)"><animateTransform attributeName="transform" type="translate" from="36 0" to="-64 0" dur="3.4s" repeatCount="indefinite"/></path>')
a('</g>')
for c in range(10):
    txt=f'{random.randint(10,99)}{random.choice("ABCDEF")}{random.randint(0,9)}'
    a(TXT(850+c*40,468,txt,cap=8,track=1,sw=.4,inner=f'<animate attributeName="opacity" values="1;.2;1" dur="{random.uniform(1.5,4):.1f}s" repeatCount="indefinite"/>'))
a(TXT(850,488,f'REPOS {REPOS:03d}  //  SINCE {SINCE}  //  UPTIME {YEARS:02d}Y',cap=8,track=1.4,sw=.4))
a(TXT(36,52,'SUBJECT R-106',cap=21,track=2,fill="#ff3d8b",extra='opacity="0"',inner='<animate attributeName="opacity" values="0;0;.8;0;0;0;.7;0" keyTimes="0;.3;.31;.33;.7;.71;.73;1" dur="4s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;-5 1;0 0;4 -1" dur="4s" repeatCount="indefinite" calcMode="discrete"/>'))
for k in range(8):
    bx=random.randint(30,1150); by=random.randint(70,490); bw=random.randint(30,160); bh=random.choice((2,3,5,8))
    d=random.uniform(2.5,6); t0=random.uniform(0,.8)
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{C}" opacity="0"><animate attributeName="opacity" values="0;0;.85;0;.5;0;0" keyTimes="0;{t0:.2f};{t0+.02:.2f};{t0+.04:.2f};{t0+.06:.2f};{t0+.08:.2f};1" dur="{d:.1f}s" repeatCount="indefinite"/></rect>')
a('</g>')
# overlays
a('</g>')
a(f'<rect width="1280" height="520" fill="url(#scan)" pointer-events="none"/>')
a(f'<rect x="0" y="0" width="1280" height="60" fill="{C}" opacity=".06"><animate attributeName="y" values="-60;520" dur="7s" repeatCount="indefinite"/></rect>')
a('<defs>'+''.join(f'<path id="{k}" d="{v}"/>' for k,v in GL.items())+'</defs></svg>')
open(os.path.join(HERE,'card-wide.svg'),'w').write('\n'.join(o))
