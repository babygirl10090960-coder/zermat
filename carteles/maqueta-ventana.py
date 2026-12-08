import random
random.seed(12)
W,H=1400,1500
o=[];A=o.append
cols=['#ffd23f','#35d07f','#3fa9f5','#ff5a6e','#ffffff','#ff9de2']
def foco(x,y,c,ang=0,s=1):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s})"><circle cy="10" r="22" fill="{c}" opacity=".45" filter="url(#bl)"/>'
            f'<rect x="-4" y="-6" width="8" height="7" fill="#203b2a"/><ellipse cy="10" rx="7.5" ry="12" fill="{c}"/><ellipse cx="-2.5" cy="6" rx="2" ry="4" fill="#fff" opacity=".6"/></g>')
def cuerda(pts,s=1.2):
    out=''
    for i in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; mx,my=(x0+x1)/2,(y0+y1)/2+22
        out+=f'<path d="M{x0} {y0} Q{mx} {my} {x1} {y1}" stroke="#1f6a3c" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M{x0} {y0} Q{mx} {my} {x1} {y1}" stroke="#2f8a4f" stroke-width="6" fill="none" stroke-dasharray="3 8" stroke-linecap="round"/>'
        for t in (.3,.7):
            bx=(1-t)**2*x0+2*(1-t)*t*mx+t*t*x1; by=(1-t)**2*y0+2*(1-t)*t*my+t*t*y1
            out+=foco(bx,by+6,cols[(i*2+int(t*3))%6],random.choice([-12,-6,8,14]),s)
    return out
A('<defs><linearGradient id="pared" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfdbe6"/><stop offset="1" stop-color="#b6c5d4"/></linearGradient>'
  '<radialGradient id="dentro" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#ffe6b5"/><stop offset=".7" stop-color="#f5b56b"/><stop offset="1" stop-color="#d98a45"/></radialGradient>'
  '<linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".5" stop-color="#e2b13f"/><stop offset="1" stop-color="#a8782a"/></linearGradient>'
  '<radialGradient id="vin" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a1230" stop-opacity=".45"/></radialGradient>'
  '<filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="5" dy="9" stdDeviation="8" flood-color="#000" flood-opacity=".3"/></filter>'
  '<filter id="bl" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="6"/></filter><filter id="bl1"><feGaussianBlur stdDeviation="1.2"/></filter></defs>')
A(f'<rect width="{W}" height="{H}" fill="url(#pared)"/>')
for y in range(10,H,34): A(f'<rect y="{y}" width="{W}" height="3" fill="#a3b4c4"/><rect y="{y+3}" width="{W}" height="2" fill="#e3ebf2" opacity=".6"/>')
# ventana: marco blanco grande
X0,Y0,X1,Y1=200,180,1200,1250
A(f'<rect x="{X0-40}" y="{Y0-40}" width="{X1-X0+80}" height="{Y1-Y0+80}" rx="8" fill="#f7f4ee" filter="url(#sombra)"/>')
A(f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" fill="url(#dentro)"/>')
# cortinas
A(f'<path d="M{X0} {Y0} h150 q-40 300 -10 560 q30 250 -20 {Y1-Y0-560} h-120Z" fill="#b3263a" opacity=".85"/><path d="M{X1} {Y0} h-150 q40 300 10 560 q-30 250 20 {Y1-Y0-560} h120Z" fill="#b3263a" opacity=".85"/>')
# cartel 18x24 pegado al vidrio (proporción 3:4)
pw=600; ph=800; px=(X0+X1)/2-pw/2; py=Y0+(Y1-Y0-ph)/2-10
A(f'<image href="cartel-navidad-arbol-18x24.png" x="{px:.0f}" y="{py:.0f}" width="{pw}" height="{ph}" filter="url(#sombra)"/>')
for cx,cy in [(px+30,py+8),(px+pw-30,py+8),(px+30,py+ph-8),(px+pw-30,py+ph-8)]:
    A(f'<rect x="{cx-26:.0f}" y="{cy-9:.0f}" width="52" height="18" fill="#fff" opacity=".55" transform="rotate(-35 {cx:.0f} {cy:.0f})"/>')
# reflejo del vidrio y divisiones
A(f'<path d="M{X0+40} {Y0} L{X0+260} {Y0} L{X0+60} {Y1} L{X0} {Y1}Z" fill="#fff" opacity=".07"/><path d="M{X1-300} {Y0} L{X1-240} {Y0} L{X1-420} {Y1} L{X1-480} {Y1}Z" fill="#fff" opacity=".06"/>')
# escarcha en las esquinas

# repisa con nieve
A(f'<rect x="{X0-70}" y="{Y1+30}" width="{X1-X0+140}" height="36" rx="4" fill="#efece4"/>')
xs=list(range(X0-74,X1+80,90)); d=f'M{X0-74} {Y1+40} '+''.join(f'Q{x+45} {Y1+random.randint(4,18)} {x+90} {Y1+random.randint(24,32)} ' for x in xs[:-1])+f'L{X1+74} {Y1+40} L{X1+74} {Y1+52} L{X0-74} {Y1+52}Z'
A(f'<path d="{d}" fill="#fbfdff"/>')
for x in range(X0-50,X1+60,48): A(f'<path d="M{x} {Y1+64} l7 0 l-3.5 {random.randint(16,40)}Z" fill="#e8f4ff" opacity=".95"/>')
# guirnalda con luces alrededor del marco
top=[(X0-40+i*(X1-X0+80)/5,Y0-40) for i in range(6)]
A(cuerda(top,1.25))
for side in (X0-40,X1+40):
    pts=[(side,Y0-40+i*(Y1-Y0+70)/5) for i in range(6)]
    A(cuerda(pts,1.1))
# moño arriba al centro
cx=(X0+X1)/2
A(f'<path d="M{cx} {Y0-40} l-60 -38 v76Z M{cx} {Y0-40} l60 -38 v76Z" fill="#d11c31"/><circle cx="{cx}" cy="{Y0-40}" r="17" fill="#b5162a"/><path d="M{cx-8} {Y0-26} l-18 64 M{cx+8} {Y0-26} l18 64" stroke="#d11c31" stroke-width="14" stroke-linecap="round"/>')
# nieve cayendo (afuera)
for _ in range(220):
    r=random.choice([1.6,2.2,2.8,3.4,4.2,5.5]); x=random.uniform(0,W); y=random.uniform(0,H)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{random.uniform(.55,.95):.2f}"{" filter=\"url(#bl1)\"" if r>4 else ""}/>')
A(f'<rect width="{W}" height="{H}" fill="url(#vin)"/>')
svg=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">'+''.join(o)+'</svg>'
html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Así se vería el cartel del árbol en la ventana</title><meta name="robots" content="noindex">
<style>html,body{{margin:0;background:#222}}body{{padding:24px}}.hoja{{width:{W}px;height:{H}px;margin:0 auto;overflow:hidden;border-radius:12px}}.hoja svg{{display:block}}@page{{size:{W}px {H}px;margin:0}}@media print{{body{{padding:0}}}}</style></head>
<body><div class="hoja">{svg}</div></body></html>'''
open('/home/user/zermat/carteles/maqueta-ventana.html','w').write(html)
