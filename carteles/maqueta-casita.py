import random, math
random.seed(4)
W,H0=1600,1200
T=420
PATIO=190
H=H0+T+PATIO
o=[];A=o.append
cols=['#ffd23f','#35d07f','#3fa9f5','#ff5a6e','#ffffff','#ff9de2']
def foco(x,y,c,ang=0,s=1):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s})"><circle cy="10" r="20" fill="{c}" opacity=".45" filter="url(#bl)"/>'
            f'<rect x="-4" y="-6" width="8" height="7" fill="#203b2a"/><ellipse cy="10" rx="7" ry="11" fill="{c}"/><ellipse cx="-2.5" cy="6" rx="2" ry="4" fill="#fff" opacity=".6"/></g>')
def guirnalda(x0,x1,y,caida,paso,s=1,verde=True):
    d=f'M{x0} {y} '; pts=[]
    x=x0
    while x<x1:
        nx=min(x+paso,x1); d+=f'Q{(x+nx)/2} {y+caida} {nx} {y} '
        for t in (.25,.5,.75):
            bx=x+(nx-x)*t; by=y+caida*2*t*(1-t)*1.0; pts.append((bx,by))
        x=nx
    out=''
    if verde: out+=f'<path d="{d}" stroke="#1f6a3c" stroke-width="{14*s}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#2f8a4f" stroke-width="{6*s}" fill="none" stroke-dasharray="3 7" stroke-linecap="round"/>'
    out+=f'<path d="{d}" stroke="#203b2a" stroke-width="2" fill="none"/>'
    for i,(bx,by) in enumerate(pts): out+=foco(bx,by+4,cols[i%6],random.choice([-15,-8,6,12]),s)
    return out
A('<defs>'
  '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2f5e"/><stop offset="1" stop-color="#3a5a95"/></linearGradient>'
  '<linearGradient id="pared" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfdbe6"/><stop offset="1" stop-color="#b9c8d6"/></linearGradient>'
  '<linearGradient id="vidrio" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfaf6"/><stop offset="1" stop-color="#d9dfe6"/></linearGradient>'
  '<linearGradient id="puerta" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d1424"/><stop offset=".5" stop-color="#9c1f31"/><stop offset="1" stop-color="#7d1424"/></linearGradient>'
  '<linearGradient id="piso" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7a6c"/><stop offset="1" stop-color="#6d5f53"/></linearGradient>'
  '<linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".5" stop-color="#e2b13f"/><stop offset="1" stop-color="#a8782a"/></linearGradient>'
  '<linearGradient id="pino" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f9a58"/><stop offset="1" stop-color="#145e34"/></linearGradient>'
  '<radialGradient id="luz"><stop offset="0" stop-color="#ffffff" stop-opacity=".7"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
  '<radialGradient id="vin" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a1230" stop-opacity=".5"/></radialGradient>'
  '<filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="6" dy="10" stdDeviation="9" flood-color="#000" flood-opacity=".35"/></filter>'
  '<filter id="contorno" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="2.2" result="d"/><feFlood flood-color="#7d8594"/><feComposite in2="d" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
  '<filter id="bl" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="6"/></filter><filter id="bl1"><feGaussianBlur stdDeviation="1.2"/></filter><filter id="bl3"><feGaussianBlur stdDeviation="30"/></filter>'
  '<pattern id="celos" width="34" height="34" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="34" height="34" fill="#6d5f53"/><rect width="9" height="34" fill="#f4f1ea"/><rect width="34" height="9" fill="#f4f1ea"/></pattern>'
  '</defs>')
A(f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>')
# estrellitas en el cielo
for _ in range(40): A(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,T):.0f}" r="{random.choice([1,1.5,2])}" fill="#fff" opacity="{random.uniform(.4,.9):.2f}"/>')
# torre con campanario y aguja (tipo iglesia)
A('<rect x="745" y="118" width="110" height="160" fill="url(#pared)"/>')
for y in range(126,278,22): A(f'<rect x="745" y="{y}" width="110" height="3" fill="#a3b4c4"/>')
A('<path d="M772 230 v-52 a28 28 0 0 1 56 0 v52Z" fill="#26324d"/><path d="M786 196 q14 -26 28 0 l4 14 h-36Z" fill="url(#oro)"/><circle cx="800" cy="214" r="5" fill="#a8782a"/>')
A('<rect x="738" y="110" width="124" height="14" rx="3" fill="#f4f1ea"/>')
A('<path d="M732 114 L800 22 L868 114Z" fill="#3b3438"/><path d="M800 22 L868 114 L842 114Z" fill="#000" opacity=".2"/>')
A('<path d="M800 26 L738 110" stroke="#fbfdff" stroke-width="7" stroke-linecap="round"/><path d="M800 26 L862 110" stroke="#fbfdff" stroke-width="5" stroke-linecap="round" opacity=".9"/>')
A('<circle cx="800" cy="24" r="34" fill="#ffe27a" opacity=".45" filter="url(#bl)"/><path d="M800 -2 l7.6 15.4 17 2.5 -12.3 12 2.9 16.9 -15.2-8 -15.2 8 2.9-16.9 -12.3-12 17-2.5Z" fill="#ffd23f" stroke="#e2a93f" stroke-width="2" transform="translate(0 6)"/>')
# luces del campanario
for t in [i/9 for i in range(1,10)]:
    for lado in (-1,1):
        A(foco(800+lado*66*t, 30+84*t+6, cols[int(t*9+(lado>0)*2)%6], -lado*30, .7))
for y in range(132,272,22):
    for x in (749,851): A(f'<circle cx="{x}" cy="{y}" r="10" fill="{cols[(y//22+x)%6]}" opacity=".5" filter="url(#bl)"/><circle cx="{x}" cy="{y}" r="4" fill="{cols[(y//22+x)%6]}"/>')
A(guirnalda(742,858,128,14,29,.6,True))
A('<path d="M772 230 h56" stroke="#1f6a3c" stroke-width="8" stroke-linecap="round"/>')
for x in range(776,830,9): A(f'<circle cx="{x}" cy="232" r="7" fill="{cols[x%6]}" opacity=".5" filter="url(#bl)"/><circle cx="{x}" cy="232" r="3" fill="{cols[x%6]}"/>')
# frontón: pared triangular con ventana redonda
A(f'<path d="M-20 {T+50} L800 228 L1620 {T+50}Z" fill="url(#pared)"/><rect y="{T+40}" width="{W}" height="130" fill="url(#pared)"/>')
for y in range(250,T+150,30):
    w=min(830,(y-228)/(T+50-228)*820)
    A(f'<rect x="{800-w:.0f}" y="{y}" width="{2*w:.0f}" height="3" fill="#a3b4c4"/>')
A('<circle cx="800" cy="330" r="56" fill="#f7f4ee" filter="url(#sombra)"/><circle cx="800" cy="330" r="44" fill="#26324d"/><circle cx="800" cy="330" r="44" fill="url(#luz)" opacity=".5"/>')
A('<circle cx="800" cy="330" r="30" fill="none" stroke="#1f6a3c" stroke-width="14"/><circle cx="800" cy="330" r="30" fill="none" stroke="#2f8a4f" stroke-width="5" stroke-dasharray="3 6"/>')
for k in range(8): a=k*math.pi/4; A(f'<circle cx="{800+30*math.cos(a):.0f}" cy="{330+30*math.sin(a):.0f}" r="4.5" fill="#d11c31"/>')
A('<path d="M786 352 l-12 18 M814 352 l12 18" stroke="#d11c31" stroke-width="6" stroke-linecap="round"/><path d="M800 356 l-16 -10 v20Z M800 356 l16 -10 v20Z" fill="#d11c31"/>')
# aleros del techo con nieve y luces
A(f'<path d="M-30 {T+58} L800 220 L1630 {T+58}" stroke="#3b3438" stroke-width="40" fill="none" stroke-linejoin="round"/>')
# nieve gruesa sobre el techo
for lado in (-1,1):
    x0,y0,x1,y1=800,200,800+lado*840,T+40
    n=26; top=[];
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
        top.append((x,y-(4+26*min(1,t*3))*random.uniform(.75,1.2)))
    d=f'M{x0} {y0+14} L{x1} {y1+14} L{top[-1][0]:.0f} {top[-1][1]:.0f} '
    for (xa,ya),(xb,yb) in zip(reversed(top[1:]),reversed(top[:-1])):
        d+=f'Q{(xa+xb)/2:.0f} {min(ya,yb)-min(12,abs(xa-800)/25):.0f} {xb:.0f} {yb:.0f} '
    A(f'<path d="{d}Z" fill="#fbfdff"/><path d="{d}Z" fill="none" stroke="#dfe8f3" stroke-width="2"/>')
    for i in range(1,n):
        t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t+34
        if random.random()<.7: A(f'<path d="M{x-4:.0f} {y:.0f} l8 0 l-4 {random.randint(14,36)}Z" fill="#e8f4ff" opacity=".95"/>')
A('<path d="M786 46 Q800 20 814 46 Q800 56 786 46Z" fill="#fbfdff"/>')
A('<ellipse cx="800" cy="112" rx="70" ry="9" fill="#fbfdff"/>')

for i in range(1,34):
    t=i/34
    for lado in (-1,1):
        x=800+lado*830*t; y=232+(T+58-220)*t
        A(foco(x,y+12,cols[(i+(lado>0)*3)%6],-lado*12,.9))
A(f'<g transform="translate(0 {T})">')
A(f'<rect y="150" width="{W}" height="900" fill="url(#pared)"/>')
for y in range(178,1040,30): A(f'<rect y="{y}" width="{W}" height="3" fill="#a3b4c4"/><rect y="{y+3}" width="{W}" height="2" fill="#e3ebf2" opacity=".6"/>')

A('<rect x="-20" y="140" width="1640" height="22" fill="#f4f1ea"/>')
for x in range(30,1600,70): A(f'<path d="M{x} 160 l6 0 l-3 {random.randint(14,34)}Z" fill="#e8f4ff" opacity=".9"/>')
A(guirnalda(0,1600,166,30,80,1,False))
# ventana izquierda: Peluche esperando
def ventana(x0):
    A(f'<rect x="{x0}" y="218" width="430" height="392" rx="6" fill="#f7f4ee" filter="url(#sombra)"/><rect x="{x0+20}" y="238" width="390" height="352" fill="url(#vidrio)"/><circle cx="{x0+215}" cy="420" r="220" fill="url(#luz)"/>')
def ventana_fin(x0):
    A(f'<path d="M{x0+40} 258 L{x0+150} 258 L{x0+60} 580 L{x0+20} 580Z" fill="#fff" opacity=".08"/>')
    A(guirnalda(x0,x0+430,226,40,105,1.05,True))
    A(f'<path d="M{x0-10} 606 Q{x0+10} 588 {x0+70} 594 T{x0+210} 590 T{x0+350} 594 T{x0+440} 604 L{x0+440} 620 L{x0-10} 620Z" fill="#fbfdff"/><rect x="{x0-12}" y="608" width="454" height="16" fill="#f4f1ea"/>')
ventana(70)
A('<rect x="90" y="238" width="390" height="352" fill="#a9b8ca" opacity=".75"/><circle cx="285" cy="440" r="170" fill="url(#luz)"/>')
A('<ellipse cx="285" cy="588" rx="120" ry="16" fill="#c9cfd8"/>')
idx_perro=len(o)
ventana_fin(70)
# ventana derecha con un arbolito con luces adentro
X=1100; ventana(X)
tx,tt,tb=X+215,282,560
A(f'<circle cx="{tx}" cy="{(tt+tb)//2}" r="170" fill="#fff6d8" opacity=".55" filter="url(#bl3)"/>')
A(f'<rect x="{tx-12}" y="{tb-10}" width="24" height="26" fill="#6b4226"/><path d="M{tx-34} {tb+10} h68 l-8 26 h-52Z" fill="#f4f1ea" stroke="#d8d3c6" stroke-width="2"/>')
for y0,y1,w in [(tt+10,tt+120,110),(tt+70,tt+200,160),(tt+140,tb,210)]:
    d=f'M{tx} {y0} L{tx+w/2} {y1} '+''.join(f'Q{tx+w/2-(k+.5)*w/5:.0f} {y1+12} {tx+w/2-(k+1)*w/5:.0f} {y1} ' for k in range(5))+'Z'
    A(f'<path d="{d}" fill="url(#pino)"/>')
for k in range(30):
    t=k/30; y=tt+40+t*(tb-tt-60); half=16+t*88
    x=tx+random.uniform(-half*.85,half*.85); c=cols[k%6]
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{c}" opacity=".55" filter="url(#bl)"/><circle cx="{x:.0f}" cy="{y:.0f}" r="4.5" fill="{c}"/>')
A(f'<circle cx="{tx}" cy="{tt+4}" r="30" fill="#fff3b0" opacity=".6" filter="url(#bl)"/><path transform="translate({tx} {tt+6}) scale(1)" d="M0-20 5.9-6.5 20.5-6.2 9.2 3.1 13.2 17.3 0 9.2-13.2 17.3-9.2 3.1-20.5-6.2-5.9-6.5Z" fill="#ffd54a"/>')
for x,w,h,c,l in [(tx-80,46,34,'#3fa9f5','#fff'),(tx+82,40,44,'#f2c14e','#2f8a4f'),(tx+130,34,28,'#ffffff','#3fa9f5')]:
    A(f'<rect x="{x-w/2}" y="{590-h}" width="{w}" height="{h}" rx="3" fill="{c}"/><rect x="{x-4}" y="{590-h}" width="8" height="{h}" fill="{l}"/><rect x="{x-w/2}" y="{590-h/2-4}" width="{w}" height="8" fill="{l}"/>')
ventana_fin(X)
# puerta en medio
A('<rect x="665" y="270" width="270" height="770" fill="#f4f1ea" filter="url(#sombra)"/><rect x="687" y="292" width="226" height="748" fill="url(#puerta)"/>')
for y in (330,620): A(f'<rect x="715" y="{y}" width="72" height="250" rx="4" fill="none" stroke="#6a0f1d" stroke-width="5"/><rect x="813" y="{y}" width="72" height="250" rx="4" fill="none" stroke="#6a0f1d" stroke-width="5"/>')
A('<circle cx="885" cy="700" r="10" fill="#e8c165"/><circle cx="800" cy="440" r="70" fill="none" stroke="#1d6b3a" stroke-width="30"/>')
for k in range(22):
    a=k/22*2*math.pi; A(f'<circle cx="{800+70*math.cos(a):.0f}" cy="{440+70*math.sin(a):.0f}" r="12" fill="{"#2a8a4c" if k%2 else "#1b5e33"}"/>')
for a in (0.5,1.6,2.7,3.8,4.9,5.9): A(f'<circle cx="{800+70*math.cos(a):.0f}" cy="{440+70*math.sin(a):.0f}" r="8" fill="#e3263b"/>')
A('<path d="M800 500 l-34 -22 v44Z M800 500 l34 -22 v44Z" fill="#d11c31"/><circle cx="800" cy="500" r="11" fill="#b5162a"/><path d="M793 508 l-14 46 M807 508 l14 46" stroke="#d11c31" stroke-width="10" stroke-linecap="round"/>')
A(guirnalda(665,935,276,26,90,.9,True))
A('<circle cx="590" cy="430" r="110" fill="url(#luz)"/><rect x="572" y="392" width="40" height="64" rx="6" fill="#ffe7a6" stroke="#2b2b2b" stroke-width="6"/><path d="M565 392 h54 l-8 -18 h-38Z" fill="#2b2b2b"/>')
A('<rect x="978" y="430" width="34" height="52" rx="7" fill="#e9e2d2" stroke="#8a7f6a" stroke-width="3"/><circle cx="995" cy="456" r="9" fill="#e8c165" stroke="#a88a3a" stroke-width="2"/>')
# piso, escalones
A(f'<rect y="1030" width="{W}" height="44" fill="url(#piso)"/><rect y="1030" width="{W}" height="6" fill="#fbfdff"/><rect y="1074" width="{W}" height="140" fill="url(#celos)"/>')
for y,ext in [(1060,0),(1110,30),(1160,60)]:
    A(f'<rect x="{610-ext}" y="{y}" width="{380+2*ext}" height="50" fill="#8a7a6c"/><path d="M{610-ext} {y+2} q40 -14 90 -4 t110 -2 t100 2 t{80+2*ext} -2 v8 h-{380+2*ext}Z" fill="#fbfdff"/>')
# barandal
def baranda(x0,x1):
    A(f'<rect x="{x0}" y="1000" width="{x1-x0}" height="18" fill="#efece4"/>')
    for x in range(x0+18,x1-10,44): A(f'<rect x="{x}" y="628" width="16" height="372" fill="#f7f4ee"/><rect x="{x+12}" y="628" width="4" height="372" fill="#d8d3c6"/>')
    A(f'<rect x="{x0}" y="600" width="{x1-x0}" height="30" fill="#f7f4ee"/><rect x="{x0}" y="624" width="{x1-x0}" height="6" fill="#d8d3c6"/>')
    d=f'M{x0} 602 '+''.join(f'Q{x+30} {random.randint(578,588)} {x+60} {random.randint(592,598)} ' for x in range(x0,x1,60))+f'L{x1} 606 L{x0} 606Z'
    A(f'<path d="{d}" fill="#fbfdff"/>')
baranda(-10,615); baranda(985,1610)
A(guirnalda(-10,615,618,46,120,1,True)); A(guirnalda(985,1610,618,46,125,1,True))
A(guirnalda(-10,615,990,-18,95,.8,False)); A(guirnalda(985,1610,990,-18,95,.8,False))
for x in (615,941):
    A(f'<rect x="{x}" y="560" width="44" height="470" fill="#f7f4ee"/><rect x="{x+34}" y="560" width="10" height="470" fill="#d8d3c6"/><path d="M{x-6} 562 q28 -26 56 0Z" fill="#fbfdff"/>')
    for k in range(9):
        yy=590+k*48; c=cols[k%6]; A(f'<circle cx="{x+(8 if k%2 else 36)}" cy="{yy}" r="14" fill="{c}" opacity=".45" filter="url(#bl)"/><circle cx="{x+(8 if k%2 else 36)}" cy="{yy}" r="6" fill="{c}"/>')
    A(f'<path d="M{x+4} 600 l-14 -12 v24Z M{x+40} 600 l14 -12 v24Z" fill="#d11c31"/><circle cx="{x+22}" cy="600" r="8" fill="#b5162a"/>')
# letrero Zermat Internacional en el barandal derecho
A('<ellipse cx="1300" cy="800" rx="260" ry="190" fill="#fff3c8" opacity=".3" filter="url(#bl3)"/>')
A('<g filter="url(#sombra)"><rect x="1080" y="672" width="440" height="250" rx="14" fill="url(#oro)"/><rect x="1090" y="682" width="420" height="230" rx="10" fill="#14285a"/></g>')
A('<rect x="1102" y="694" width="396" height="206" rx="7" fill="none" stroke="#e2b13f" stroke-width="2" opacity=".8"/>')
A('<text x="1300" y="778" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="70" letter-spacing="6" fill="#f6dc93">ZERMAT</text>')
A('<text x="1300" y="818" text-anchor="middle" font-family="Outfit,Arial,sans-serif" font-weight="700" font-size="22" letter-spacing="9" fill="#ffffff">INTERNACIONAL</text>')
A('<path d="M1180 842 h240" stroke="#e2b13f" stroke-width="1.5" opacity=".7"/>')
A('<text x="1300" y="874" text-anchor="middle" font-family="Outfit,Arial,sans-serif" font-size="17" fill="#d9e2f2">Distribuidora independiente · Araceli Urquiza</text>')
A('<path d="M1076 676 q60 -16 120 -6 t130 -4 t198 6 v10 h-448Z" fill="#fbfdff"/>')
for x,y in [(1092,740),(1508,740),(1092,860),(1508,860)]: A(f'<rect x="{x-5}" y="{y-12}" width="10" height="24" rx="3" fill="#222"/>')
# cartel grande del árbol en el barandal izquierdo
A('<ellipse cx="300" cy="820" rx="240" ry="260" fill="#fff3c8" opacity=".3" filter="url(#bl3)"/>')
A('<g filter="url(#sombra)"><rect x="128" y="592" width="324" height="430" rx="8" fill="url(#oro)"/><rect x="136" y="600" width="308" height="414" rx="5" fill="#fffaf0"/></g>')
A('<image href="cartel-navidad-arbol-18x24.png" x="142" y="606" width="296" height="395"/>')
A('<path d="M124 594 q50 -14 100 -4 t110 -3 t122 5 v8 h-332Z" fill="#fbfdff"/>')
for x,y in [(140,700),(440,700),(140,940),(440,940)]: A(f'<rect x="{x-5}" y="{y-12}" width="10" height="24" rx="3" fill="#222"/>')
# Peluche: toy poodle color champaña con collar rojo
def poodle(x,y,k=1.5):
    c1,c2,c3='#f3e4cf','#e3c9a6','#fffaf2'; cafe='#d2ad80'
    g=f'<g transform="translate({x} {y}) scale({k})">'
    g+=f'<ellipse cx="0" cy="4" rx="62" ry="10" fill="#000" opacity=".18"/>'
    for cx,cy,r in [(46,-78,16),(40,-92,14)]: g+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{cafe}"/>'
    g+=f'<path d="M28 -64 q14 -12 14 -22" stroke="{c2}" stroke-width="7" fill="none"/>'
    for cx,cy,r in [(10,-40,34),(-12,-52,30),(18,-66,26),(-4,-24,28),(24,-24,24)]: g+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c2}"/>'
    g+=f'<ellipse cx="24" cy="-50" rx="16" ry="20" fill="{cafe}" opacity=".9"/>'
    for cx,cy,r in [(-6,-46,28),(10,-30,24),(-20,-30,20)]: g+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c1}"/>'
    for lx in (-22,2):
        g+=f'<rect x="{lx}" y="-34" width="12" height="30" rx="6" fill="{c1}"/><circle cx="{lx+6}" cy="-4" r="11" fill="{c3}"/>'
    g+=f'<path d="M-30 -78 q22 12 44 0 l-2 10 q-20 10 -40 0Z" fill="#d11c31"/><circle cx="-8" cy="-66" r="5" fill="#f2c14e" stroke="#a8782a" stroke-width="1.5"/>'
    g+=f'<ellipse cx="-36" cy="-96" rx="15" ry="28" fill="{cafe}"/><ellipse cx="22" cy="-96" rx="15" ry="28" fill="{cafe}"/>'
    for cx,cy,r in [(-36,-74,10),(22,-74,10)]: g+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{cafe}"/>'
    g+=f'<circle cx="-7" cy="-108" r="30" fill="{c1}"/>'
    for cx,cy,r in [(-7,-140,20),(-22,-134,14),(8,-134,14)]: g+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c3}"/>'
    g+=f'<ellipse cx="-7" cy="-92" rx="16" ry="12" fill="{c3}"/><ellipse cx="-7" cy="-98" rx="5.5" ry="4.5" fill="#2a1a14"/>'
    g+=f'<path d="M-7 -93 q-5 6 -9 3 M-7 -93 q5 6 9 3" stroke="#2a1a14" stroke-width="1.6" fill="none" stroke-linecap="round"/><path d="M-10 -86 q3 7 6 0Z" fill="#e98a9a"/>'
    g+=f'<ellipse cx="5" cy="-113" rx="12" ry="11" fill="{cafe}" opacity=".85"/>'
    for ex in (-19,5): g+=f'<circle cx="{ex}" cy="-112" r="5.2" fill="#2a1a14"/><circle cx="{ex+1.8}" cy="-114" r="1.7" fill="#fff"/>'
    g+=f'<circle cx="-24" cy="-100" r="5" fill="#f3a6b0" opacity=".5"/><circle cx="10" cy="-100" r="5" fill="#f3a6b0" opacity=".5"/>'
    return g+'</g>'

o.insert(idx_perro,poodle(270,592,1.72)+'<g transform="translate(395 300) rotate(6)"><path d="M-22 -40 L0 -58 L22 -40" stroke="#8a7a6c" stroke-width="2" fill="none"/><rect x="-52" y="-40" width="104" height="40" rx="12" fill="#fffaf0" stroke="#2f8a4f" stroke-width="3"/><text x="0" y="-13" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="21" fill="#1f6a3c">Peluche</text></g>')
# más luces en la casita
def hilera(x0,y0,x1,y1,n,r=5):
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t; c=cols[(i+int(x0))%6]
        A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*2.6:.0f}" fill="{c}" opacity=".5" filter="url(#bl)"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}"/>')
for x0 in (70,1100):
    hilera(x0+4,250,x0+4,600,10); hilera(x0+426,250,x0+426,600,10)
hilera(669,300,669,1020,20); hilera(931,300,931,1020,20)
hilera(6,190,6,1020,22); hilera(1594,190,1594,1020,22)
A(guirnalda(-10,1610,1040,14,70,.8,False))
for y,ext in [(1060,0),(1110,30),(1160,60)]:
    hilera(612-ext,y+44,988+ext,y+44,int((380+2*ext)/28),4)
# nieve en el suelo y arbustos
A('<path d="M0 1150 Q200 1110 420 1140 T560 1150 L560 1200 L0 1200Z" fill="#f4f8ff"/><path d="M1040 1160 Q1300 1120 1620 1150 L1620 1200 L1040 1200Z" fill="#f4f8ff"/>')
for cx,cy,k in [(90,1120,1),(300,1135,.8),(1180,1130,.85),(1420,1125,1)]:
    for dx,dy,r in [(-50,10,42),(0,-8,52),(48,8,44),(-20,24,40),(28,26,40)]: A(f'<circle cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" r="{r*k:.0f}" fill="#1f6a3c"/>')
    for dx,dy,r in [(-50,-6,30),(0,-30,38),(46,-8,30)]: A(f'<ellipse cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" rx="{r*k:.0f}" ry="{r*k*.55:.0f}" fill="#fbfdff"/>')
    for dx,dy in [(-30,18),(20,8),(40,30),(-6,34)]:
        c=random.choice(cols); A(f'<circle cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" r="10" fill="{c}" opacity=".45" filter="url(#bl)"/><circle cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" r="5" fill="{c}"/>')
# patio con nieve y tres perrotes (mezcla de pitbull) cuidando la casita
A(f'<rect y="1185" width="{W}" height="{PATIO+40}" fill="#eef4fb"/><path d="M0 1190 Q300 1160 600 1185 T1200 1180 T1620 1185 L1620 1230 L0 1230Z" fill="#f7fbff"/>')
for _ in range(60): A(f'<ellipse cx="{random.uniform(0,W):.0f}" cy="{random.uniform(1220,1200+PATIO):.0f}" rx="{random.uniform(20,60):.0f}" ry="4" fill="#dbe5f0" opacity=".7"/>')
def letrero(x,y,nombre):
    return (f'<g transform="translate({x} {y})"><rect x="-6" y="-10" width="12" height="50" fill="#6b4226"/><rect x="-62" y="-34" width="124" height="40" rx="6" fill="#9a6a43" stroke="#6b4226" stroke-width="3"/>'
            f'<path d="M-58 -34 q58 -12 116 0" stroke="#fbfdff" stroke-width="7" stroke-linecap="round"/><text x="0" y="-6" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="24" fill="#fff8e6">{nombre}</text></g>')
def pitbull(x,y,k,col,osc,blanco,panuelo,contorno=False,mancha=False):
    g=f'<g transform="translate({x} {y}) scale({k})"'+(' filter="url(#contorno)"' if contorno else '')+'>'
    g+=f'<ellipse cx="0" cy="2" rx="80" ry="12" fill="#5a6a80" opacity=".25"/>'
    g+=f'<path d="M52 -14 q34 -6 40 -34" stroke="{col}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    for sx in (-1,1): g+=f'<ellipse cx="{sx*40}" cy="-34" rx="34" ry="36" fill="{col}"/><ellipse cx="{sx*46}" cy="-6" rx="22" ry="9" fill="{col}"/>'
    g+=f'<path d="M-50 -40 Q-56 -120 -30 -140 L30 -140 Q56 -120 50 -40 Q0 -20 -50 -40Z" fill="{col}"/>'
    g+=f'<path d="M-20 -128 Q0 -136 20 -128 Q26 -80 0 -46 Q-26 -80 -20 -128Z" fill="{blanco}"/>'
    for lx in (-30,12):
        g+=f'<rect x="{lx}" y="-92" width="18" height="88" rx="8" fill="{col}"/><ellipse cx="{lx+9}" cy="-4" rx="13" ry="8" fill="{blanco}"/>'
    g+=f'<path d="M-44 -190 L-50 -236 L-18 -206Z M44 -190 L50 -236 L18 -206Z" fill="{osc}"/><path d="M-42 -196 L-46 -224 L-26 -206Z M42 -196 L46 -224 L26 -206Z" fill="#c98f8f" opacity=".5"/>'
    if mancha: g+='<path d="M-44 -190 L-50 -236 L-18 -206Z" fill="#1f1b1c"/>'
    g+=f'<ellipse cx="0" cy="-176" rx="48" ry="40" fill="{col}"/>'
    for sx in (-1,1): g+=f'<circle cx="{sx*30}" cy="-158" r="24" fill="{col}"/>'
    g+=f'<path d="M-6 -214 Q0 -220 6 -214 L10 -160 L-10 -160Z" fill="{blanco}"/>'
    g+=f'<ellipse cx="0" cy="-146" rx="28" ry="20" fill="{blanco}"/>'
    g+=f'<ellipse cx="0" cy="-156" rx="11" ry="7.5" fill="#2a2222"/><ellipse cx="-3" cy="-158" rx="3" ry="2" fill="#fff" opacity=".6"/>'
    g+=f'<path d="M-18 -136 Q0 -144 18 -136 Q0 -128 -18 -136Z" fill="#3a1f22"/><path d="M-12 -139 l3 7 l3 -7Z M6 -139 l3 7 l3 -7Z" fill="#fff"/><path d="M0 -149 v8" stroke="#2a2222" stroke-width="2.2" stroke-linecap="round"/>'
    
    if mancha: g+='<ellipse cx="-20" cy="-182" rx="17" ry="15" fill="#1f1b1c" transform="rotate(-12 -20 -182)"/>'
    for sx in (-1,1):
        g+=f'<circle cx="{sx*19}" cy="-180" r="6" fill="#2a1a14"/><circle cx="{sx*19+2}" cy="-182" r="2" fill="#fff"/>'
        g+=f'<path d="M{sx*32} -193 L{sx*8} -181" stroke="{osc}" stroke-width="8" stroke-linecap="round"/><path d="M{sx*6} -196 q{sx*4} 6 {sx*2} 12" stroke="{osc}" stroke-width="2.5" fill="none" opacity=".6"/>'
    g+=f'<path d="M-40 -126 Q0 -110 40 -126" stroke="#1d1a1a" stroke-width="11" fill="none"/>'
    for t in range(-3,4): g+=f'<path d="M{t*10-4} {-118+abs(t)*1.8:.1f} l4 -9 l4 9Z" fill="#cfd4da"/>'
    g+=f'<text x="0" y="-92" text-anchor="middle" font-family="Outfit,Arial,sans-serif" font-weight="800" font-size="1" fill="none">{panuelo}</text>'
    return g+'</g>'
A(pitbull(800,1064,1.0,'#3a3436','#1f1b1c','#f4f1ea','Crazy'))
A(pitbull(935,1114,1.08,'#d6b285','#9c7a52','#fbf5ea','Charlie'))
A(pitbull(655,1164,1.12,'#efeae2','#a89d90','#ffffff','Naila',True,True))
A(letrero(470,1262,'Naila')); A(letrero(800,1300,'Crazy')); A(letrero(1130,1262,'Charlie'))
A('</g>')
# nieve cayendo
for _ in range(700):
    r=random.choice([1.6,2.2,2.8,3.4,4.2,5.5]); x=random.uniform(0,W); y=random.uniform(0,H)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{random.uniform(.55,.95):.2f}"{" filter=\"url(#bl1)\"" if r>4 else ""}/>')
A(f'<rect width="{W}" height="{H}" fill="url(#vin)"/>')
svg=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">'+''.join(o)+'</svg>'
html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Así se verían los carteles en la casita</title><meta name="robots" content="noindex">
<style>html,body{{margin:0;background:#222}}body{{padding:24px}}.hoja{{width:{W}px;height:{H}px;margin:0 auto;overflow:hidden;border-radius:12px}}.hoja svg{{display:block}}@page{{size:{W}px {H}px;margin:0}}@media print{{body{{padding:0}}}}</style></head>
<body><div class="hoja">{svg}</div></body></html>'''
open('/home/user/zermat/carteles/maqueta-casita.html','w').write(html)
