import random, math
random.seed(4)
W,H0=1600,1200
T=420
H=H0+T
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
A(f'<path d="M-30 {T+40} L800 200 L1630 {T+40}" stroke="#fbfdff" stroke-width="14" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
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
# ventana grande con el árbol
A('<rect x="70" y="218" width="420" height="392" rx="6" fill="#f7f4ee" filter="url(#sombra)"/><rect x="90" y="238" width="380" height="352" fill="url(#vidrio)"/><circle cx="280" cy="420" r="220" fill="url(#luz)"/>')
A('<rect x="153" y="255" width="254" height="334" rx="4" fill="url(#oro)" filter="url(#sombra)"/><image href="cartel-navidad-arbol-18x24.png" x="160" y="262" width="240" height="320"/>')
A('<path d="M110 258 L220 258 L130 580 L90 580Z" fill="#fff" opacity=".08"/>')
A(guirnalda(70,490,226,40,105,1.05,True))
A('<path d="M60 606 Q80 588 140 594 T280 590 T420 594 T500 604 L500 620 L60 620Z" fill="#fbfdff"/><rect x="58" y="608" width="444" height="16" fill="#f4f1ea"/>')
# puerta
A('<rect x="1000" y="270" width="270" height="770" fill="#f4f1ea" filter="url(#sombra)"/><rect x="1022" y="292" width="226" height="748" fill="url(#puerta)"/>')
for y in (330,620): A(f'<rect x="1050" y="{y}" width="72" height="250" rx="4" fill="none" stroke="#6a0f1d" stroke-width="5"/><rect x="1148" y="{y}" width="72" height="250" rx="4" fill="none" stroke="#6a0f1d" stroke-width="5"/>')
A('<circle cx="1220" cy="700" r="10" fill="#e8c165"/><circle cx="1135" cy="440" r="70" fill="none" stroke="#1d6b3a" stroke-width="30"/>')
for k in range(22):
    a=k/22*2*math.pi; A(f'<circle cx="{1135+70*math.cos(a):.0f}" cy="{440+70*math.sin(a):.0f}" r="12" fill="{"#2a8a4c" if k%2 else "#1b5e33"}"/>')
for a in (0.5,1.6,2.7,3.8,4.9,5.9): A(f'<circle cx="{1135+70*math.cos(a):.0f}" cy="{440+70*math.sin(a):.0f}" r="8" fill="#e3263b"/>')
A('<path d="M1135 500 l-34 -22 v44Z M1135 500 l34 -22 v44Z" fill="#d11c31"/><circle cx="1135" cy="500" r="11" fill="#b5162a"/><path d="M1128 508 l-14 46 M1142 508 l14 46" stroke="#d11c31" stroke-width="10" stroke-linecap="round"/>')
A(guirnalda(1000,1270,276,26,90,.9,True))
A('<circle cx="1325" cy="430" r="120" fill="url(#luz)"/><rect x="1305" y="392" width="40" height="64" rx="6" fill="#ffe7a6" stroke="#2b2b2b" stroke-width="6"/><path d="M1298 392 h54 l-8 -18 h-38Z" fill="#2b2b2b"/>')
A('<rect x="1290" y="640" width="34" height="52" rx="7" fill="#e9e2d2" stroke="#8a7f6a" stroke-width="3"/><circle cx="1307" cy="666" r="9" fill="#e8c165" stroke="#a88a3a" stroke-width="2"/>')
# piso, escalones
A(f'<rect y="1030" width="{W}" height="44" fill="url(#piso)"/><rect y="1030" width="{W}" height="6" fill="#fbfdff"/><rect y="1074" width="{W}" height="140" fill="url(#celos)"/>')
for y,ext in [(1060,0),(1110,30),(1160,60)]:
    A(f'<rect x="{960-ext}" y="{y}" width="{380+2*ext}" height="50" fill="#8a7a6c"/><path d="M{960-ext} {y+2} q40 -14 90 -4 t110 -2 t100 2 t{80+2*ext} -2 v8 h-{380+2*ext}Z" fill="#fbfdff"/>')
# barandal
def baranda(x0,x1):
    A(f'<rect x="{x0}" y="1000" width="{x1-x0}" height="18" fill="#efece4"/>')
    for x in range(x0+18,x1-10,44): A(f'<rect x="{x}" y="628" width="16" height="372" fill="#f7f4ee"/><rect x="{x+12}" y="628" width="4" height="372" fill="#d8d3c6"/>')
    A(f'<rect x="{x0}" y="600" width="{x1-x0}" height="30" fill="#f7f4ee"/><rect x="{x0}" y="624" width="{x1-x0}" height="6" fill="#d8d3c6"/>')
    d=f'M{x0} 602 '+''.join(f'Q{x+30} {random.randint(578,588)} {x+60} {random.randint(592,598)} ' for x in range(x0,x1,60))+f'L{x1} 606 L{x0} 606Z'
    A(f'<path d="{d}" fill="#fbfdff"/>')
baranda(-10,950); baranda(1350,1610)
# más luces en la cerca: guirnalda verde con foquitos sobre el barandal y otra hilera abajo
A(guirnalda(-10,950,618,46,120,1,True)); A(guirnalda(1350,1610,618,46,130,1,True))
A(guirnalda(-10,950,990,-18,95,.8,False)); A(guirnalda(1350,1610,990,-18,95,.8,False))
for x in (920,1350):
    A(f'<rect x="{x}" y="560" width="44" height="470" fill="#f7f4ee"/><rect x="{x+34}" y="560" width="10" height="470" fill="#d8d3c6"/><path d="M{x-6} 562 q28 -26 56 0Z" fill="#fbfdff"/>')
    for k in range(9):
        yy=590+k*48; c=cols[k%6]; A(f'<circle cx="{x+(8 if k%2 else 36)}" cy="{yy}" r="14" fill="{c}" opacity=".45" filter="url(#bl)"/><circle cx="{x+(8 if k%2 else 36)}" cy="{yy}" r="6" fill="{c}"/>')
    A(f'<path d="M{x+4} 600 l-14 -12 v24Z M{x+40} 600 l14 -12 v24Z" fill="#d11c31"/><circle cx="{x+22}" cy="600" r="8" fill="#b5162a"/>')
# cartel grande del árbol (18x24), con marco dorado y luz
A('<ellipse cx="740" cy="760" rx="300" ry="340" fill="#fff3c8" opacity=".35" filter="url(#bl3)"/>')
A('<g filter="url(#sombra)"><rect x="512" y="414" width="456" height="602" rx="10" fill="url(#oro)"/><rect x="522" y="424" width="436" height="582" rx="6" fill="#fffaf0"/></g>')
A('<image href="cartel-navidad-arbol-18x24.png" x="530" y="435" width="420" height="560"/>')
A('<path d="M508 416 q60 -18 120 -6 t140 -4 t204 6 v10 h-464Z" fill="#fbfdff"/>')
for x,y in [(528,640),(952,640),(528,960),(952,960)]: A(f'<rect x="{x-6}" y="{y-14}" width="12" height="28" rx="3" fill="#222"/>')
# pino navideño decorado (a la derecha del porche)
px,top,base=1462,300,1030
A(f'<ellipse cx="{px}" cy="{base+4}" rx="130" ry="16" fill="#000" opacity=".18"/><rect x="{px-34}" y="{base-70}" width="68" height="74" rx="6" fill="#9c1f31"/><rect x="{px-40}" y="{base-78}" width="80" height="16" rx="4" fill="#7d1424"/>')
pisos=[(top+20,top+210,70,150),(top+140,top+380,110,190),(top+290,base-70,150,230)]
for i,(y0,y1,w0,w1) in enumerate(pisos):
    d=f'M{px} {y0} L{px+w1/2} {y1} '+''.join(f'Q{px+w1/2-(k+.5)*w1/5:.0f} {y1+18} {px+w1/2-(k+1)*w1/5:.0f} {y1} ' for k in range(5))+'Z'
    A(f'<path d="{d}" fill="url(#pino)"/>')
    for k in range(5):
        sx=px-w1/2+10+k*(w1-20)/4; A(f'<ellipse cx="{sx:.0f}" cy="{y1-2}" rx="{w1/11:.0f}" ry="6" fill="#fbfdff" opacity=".95"/>')
    A(f'<path d="M{px} {y0} l-16 26 q16 8 32 0Z" fill="#fbfdff" opacity=".9"/>')
# luces y esferas del pino
for k in range(34):
    t=k/34; y=top+60+t*(base-140-top-60); half=40+t*120
    x=px+random.uniform(-half*.85,half*.85); c=cols[k%6]
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{c}" opacity=".5" filter="url(#bl)"/><circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{c}"/>')
for k in range(12):
    t=(k+.5)/12; y=top+80+t*(base-160-top-80); half=40+t*115
    x=px+random.uniform(-half*.8,half*.8); c=random.choice(['#e3263b','#f2c14e','#3fa9f5','#e3263b'])
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{c}"/><circle cx="{x-3:.0f}" cy="{y-4:.0f}" r="3.5" fill="#fff" opacity=".7"/>')
A(f'<circle cx="{px}" cy="{top+6}" r="46" fill="#fff3b0" opacity=".5" filter="url(#bl)"/><path transform="translate({px} {top+8}) scale(1.6)" d="M0-20 5.9-6.5 20.5-6.2 9.2 3.1 13.2 17.3 0 9.2-13.2 17.3-9.2 3.1-20.5-6.2-5.9-6.5Z" fill="#ffd54a" stroke="#fff3b0" stroke-width="1.2"/>')
# regalitos al pie del pino
for x,w,h,c,l in [(1370,70,56,'#3fa9f5','#fff'),(1560,64,70,'#f2c14e','#d11c31')]:
    A(f'<rect x="{x-w/2}" y="{1030-h}" width="{w}" height="{h}" rx="4" fill="{c}"/><rect x="{x-5}" y="{1030-h}" width="10" height="{h}" fill="{l}"/><rect x="{x-w/2}" y="{1030-h/2-5}" width="{w}" height="10" fill="{l}"/><path d="M{x} {1030-h} l-14 -12 v14Z M{x} {1030-h} l14 -12 v14Z" fill="{l}"/>')
# nieve en el suelo y arbustos
A('<path d="M0 1150 Q200 1110 420 1140 T880 1150 L880 1200 L0 1200Z" fill="#f4f8ff"/><path d="M1340 1170 Q1480 1130 1620 1150 L1620 1200 L1340 1200Z" fill="#f4f8ff"/>')
for cx,cy,k in [(90,1120,1),(230,1135,.8),(760,1130,.85)]:
    for dx,dy,r in [(-50,10,42),(0,-8,52),(48,8,44),(-20,24,40),(28,26,40)]: A(f'<circle cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" r="{r*k:.0f}" fill="#1f6a3c"/>')
    for dx,dy,r in [(-50,-6,30),(0,-30,38),(46,-8,30)]: A(f'<ellipse cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" rx="{r*k:.0f}" ry="{r*k*.55:.0f}" fill="#fbfdff"/>')
    for dx,dy in [(-30,18),(20,8),(40,30),(-6,34)]:
        c=random.choice(cols); A(f'<circle cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" r="10" fill="{c}" opacity=".45" filter="url(#bl)"/><circle cx="{cx+dx*k:.0f}" cy="{cy+dy*k:.0f}" r="5" fill="{c}"/>')
A('</g>')
# nieve cayendo
for _ in range(280):
    r=random.choice([1.6,2.2,2.8,3.4,4.2,5.5]); x=random.uniform(0,W); y=random.uniform(0,H)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{random.uniform(.55,.95):.2f}"{" filter=\"url(#bl1)\"" if r>4 else ""}/>')
A(f'<rect width="{W}" height="{H}" fill="url(#vin)"/>')
svg=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">'+''.join(o)+'</svg>'
html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Así se verían los carteles en la casita</title><meta name="robots" content="noindex">
<style>html,body{{margin:0;background:#222}}body{{padding:24px}}.hoja{{width:{W}px;height:{H}px;margin:0 auto;overflow:hidden;border-radius:12px}}.hoja svg{{display:block}}@page{{size:{W}px {H}px;margin:0}}@media print{{body{{padding:0}}}}</style></head>
<body><div class="hoja">{svg}</div></body></html>'''
open('/home/user/zermat/carteles/maqueta-casita.html','w').write(html)
