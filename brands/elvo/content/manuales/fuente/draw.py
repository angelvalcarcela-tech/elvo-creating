import math
INK='#22304F'; BLUE='#3355FF'; STEEL='#9EBACE'; WATER='#BFD9F2'; TANK='#CFE3F5'
SW=1.3
DEFS='''<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="gw" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#F3F6FA"/><stop offset="1" stop-color="#D9E1EC"/></linearGradient>
<linearGradient id="gd" x1="0" x2="1"><stop offset="0" stop-color="#FAFAFA"/><stop offset=".6" stop-color="#EDEDEE"/><stop offset="1" stop-color="#CFCFD3"/></linearGradient>
<linearGradient id="gt" x1="0" x2="1"><stop offset="0" stop-color="#DCEBF8"/><stop offset=".5" stop-color="#EEF5FC"/><stop offset="1" stop-color="#C6DCF0"/></linearGradient>
<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3355FF"/></marker>
</defs></svg>'''
def f(x): return f'{x:.1f}'
def ell(cx,cy,rx,ry,fill='none',stroke=INK,sw=SW,op=1,extra=''):
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def rect(x,y,w,h,fill='#fff',stroke=INK,sw=SW,rx=0,op=1):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"/>'
def path(d,fill='none',stroke=INK,sw=SW,op=1,extra=''):
    return f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def tank(cx,yt,yb,rx,ry,fill='url(#gt)',op=.75,water=None,lid=False,wop=.85,sop=.9):
    """transparent cylinder; water = fill height from bottom (px)"""
    s=''
    if water:
        wy=yb-water
        s+=path(f'M{f(cx-rx)},{f(wy)} L{f(cx-rx)},{f(yb)} A{f(rx)},{f(ry)} 0 0 0 {f(cx+rx)},{f(yb)} L{f(cx+rx)},{f(wy)} Z',WATER,'none',0,wop)
        s+=ell(cx,wy,rx,ry,'#D6E8F8',INK,.8,sop)
    s+=path(f'M{f(cx-rx)},{f(yt)} L{f(cx-rx)},{f(yb)} A{f(rx)},{f(ry)} 0 0 0 {f(cx+rx)},{f(yb)} L{f(cx+rx)},{f(yt)} Z',fill,'none',0,op*.55)
    s+=path(f'M{f(cx-rx)},{f(yt)} L{f(cx-rx)},{f(yb)} A{f(rx)},{f(ry)} 0 0 0 {f(cx+rx)},{f(yb)} L{f(cx+rx)},{f(yt)}')
    s+=ell(cx,yt,rx,ry,'#EAF3FB',INK,SW,.35)
    return s
def base(cx,yt,yb,rx1,rx2,ry):
    s=path(f'M{f(cx-rx1)},{f(yt)} L{f(cx-rx2)},{f(yb)} A{f(rx2)},{f(ry)} 0 0 0 {f(cx+rx2)},{f(yb)} L{f(cx+rx1)},{f(yt)} Z','url(#gw)',INK)
    s+=ell(cx,yt,rx1,ry*0.85,'#F7FAFD',INK)
    return s
def dome(cx,yb,rx,h,collar=True,stem=True):
    s=''
    if stem: s+=rect(cx-rx*.22,yb,rx*.44,h*.22,'#B9B9BE',INK,.9,1)
    s+=path(f'M{f(cx-rx)},{f(yb)} C{f(cx-rx)},{f(yb-h*1.32)} {f(cx+rx)},{f(yb-h*1.32)} {f(cx+rx)},{f(yb)} Z','url(#gw)',INK)
    if collar:
        s+=path(f'M{f(cx-rx*1.06)},{f(yb)} L{f(cx-rx*1.06)},{f(yb+h*.14)} A{f(rx*1.06)},{f(h*.12)} 0 0 0 {f(cx+rx*1.06)},{f(yb+h*.14)} L{f(cx+rx*1.06)},{f(yb)} Z','#D5D5D9',INK,1)
        s+=ell(cx,yb,rx*1.06,h*.12,'#E7E7EA',INK,1)
    return s
def cylinder(cx,yt,yb,rx,ry,tilt=0):
    n=5; h=(yb-yt)/n
    cols=['#26262A','#C98F57','#F3F3F1','#3C3C40','#D2BE98']
    s=f'<g transform="rotate({tilt} {f(cx)} {f((yt+yb)/2)})">'
    for i,c in enumerate(cols):
        y0=yt+i*h
        s+=path(f'M{f(cx-rx)},{f(y0)} L{f(cx-rx)},{f(y0+h)} L{f(cx+rx)},{f(y0+h)} L{f(cx+rx)},{f(y0)} Z',c,'none',0)
        if i==1:
            for k in range(9):
                s+=f'<circle cx="{f(cx-rx+6+ (k%5)*(2*rx-10)/4)}" cy="{f(y0+h*(.3 if k<5 else .7))}" r="2.2" fill="#8A5A2E"/>'
    s+=path(f'M{f(cx-rx)},{f(yt)} L{f(cx-rx)},{f(yb)} L{f(cx+rx)},{f(yb)} L{f(cx+rx)},{f(yt)}','none',INK,SW)
    s+=ell(cx,yb,rx,ry,'#D2BE98',INK,SW)
    s+=path(f'M{f(cx-rx)},{f(yt)} A{f(rx)},{f(ry)} 0 0 1 {f(cx+rx)},{f(yt)}','none',INK,SW)  # back rim
    s+=ell(cx,yt,rx,ry,'#7A7A80',INK,SW,.55)
    s+=ell(cx,yt,rx*.55,ry*.55,'#5B5B60',INK,.8,.8)
    s+='</g>'
    return s
def disc(cx,cy,rx,ry,thick=6):
    s=path(f'M{f(cx-rx)},{f(cy)} L{f(cx-rx)},{f(cy+thick)} A{f(rx)},{f(ry)} 0 0 0 {f(cx+rx)},{f(cy+thick)} L{f(cx+rx)},{f(cy)} Z','#E9EDF2',INK)
    s+=ell(cx,cy,rx,ry,'#FFFFFF',INK)
    s+=ell(cx,cy,rx*.78,ry*.78,'#EEF1F5',INK,.9)
    for k in range(14):
        a=2*math.pi*k/14
        s+=f'<line x1="{f(cx+rx*.22*math.cos(a))}" y1="{f(cy+ry*.22*math.sin(a))}" x2="{f(cx+rx*.76*math.cos(a))}" y2="{f(cy+ry*.76*math.sin(a))}" stroke="#B5BDC8" stroke-width=".9"/>'
    s+=ell(cx,cy,rx*.2,ry*.2,'#fff',INK,.9)
    return s
def ring(cx,cy,rx,ry,col=INK,sw=2.6):
    return ell(cx,cy,rx,ry,'none',col,sw)
def tap(x,y,s=1,flip=False):
    t=f'translate({f(x)},{f(y)}) scale({-s if flip else s},{s})'
    g=f'<g transform="{t}">'
    g+=rect(0,-6,26,12,'url(#gw)',INK,1.1,3)
    g+=rect(-9,-8,10,16,'#E3E8EF',INK,1.1,2)       # nut/perilla
    g+=path('M20,6 L20,24 L28,24 L28,6','url(#gw)',INK,1.1)
    g+=rect(10,-12,6,6,BLUE,INK,.9,1.5)             # lever
    return g+'</g>'
def arrow(x1,y1,x2,y2,w=1.9):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{BLUE}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#ah)"/>'
def rot(cx,cy,rx,ry,start=200,end=-40,w=1.9):
    """curved arrow along ellipse arc"""
    a1=math.radians(start); a2=math.radians(end)
    x1,y1=cx+rx*math.cos(a1),cy+ry*math.sin(a1); x2,y2=cx+rx*math.cos(a2),cy+ry*math.sin(a2)
    large=1 if abs(start-end)>180 else 0
    sweep=1 if end>start else 0
    return f'<path d="M{f(x1)},{f(y1)} A{f(rx)},{f(ry)} 0 {large} {sweep} {f(x2)},{f(y2)}" fill="none" stroke="{BLUE}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#ah)"/>'
def bubbles(pts,r=2.6):
    return ''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="#EAF3FB" stroke="{STEEL}" stroke-width="1"/>' for x,y in pts)
def jug(x,y,s=1,tilt=0):
    g=f'<g transform="translate({f(x)},{f(y)}) rotate({tilt}) scale({s})">'
    g+=path('M-14,-26 L-18,10 Q-18,16 -12,16 L12,16 Q18,16 18,10 L14,-26 Z','#F4F8FC',INK)
    g+=path('M-14,-26 L14,-26','none',INK)
    g+=path('M-14,-26 L-22,-30','none',INK)  # spout
    g+=path('M16,-20 Q34,-18 30,0 Q27,10 17,6','none',INK,1.6)  # handle
    g+=path('M-17,-8 L17,-8 L18,10 Q18,16 12,16 L-12,16 Q-18,16 -18,10 Z',WATER,'none',0,.9)
    return g+'</g>'
def glass(x,y,s=1):
    g=f'<g transform="translate({f(x)},{f(y)}) scale({s})">'
    g+=path('M-22,-48 L-18,0 Q-18,5 -12,5 L12,5 Q18,5 18,0 L22,-48 Z','#F4F8FC',INK)
    g+=path('M-20.5,-24 L20.5,-24 L18,0 Q18,5 12,5 L-12,5 Q-18,5 -18,0 Z',WATER,'none',0,.95)
    g+=path('M-20.5,-24 Q0,-20 20.5,-24','none',INK,.9)
    return g+'</g>'
def sparkle(x,y,r=6):
    return path(f'M{x},{y-r} L{x+r*.28},{y-r*.28} L{x+r},{y} L{x+r*.28},{y+r*.28} L{x},{y+r} L{x-r*.28},{y+r*.28} L{x-r},{y} L{x-r*.28},{y-r*.28} Z',STEEL,STEEL,.6,.9)
def shadow(cx,cy,rx,ry): return ell(cx,cy,rx,ry,'#DDE6F0','none',0,.8)
def txt(x,y,t,size=11,fill=BLUE,w=700,anchor='middle'):
    return f'<text x="{f(x)}" y="{f(y)}" font-family="I" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'
def pill(x,y,t,w=46,h=18):
    return rect(x-w/2,y-h/2,w,h,BLUE,BLUE,1,h/2)+txt(x,y+4,t,10.5,'#fff')

# ---------- stack of the whole unit ----------
def unit(cx=150,by=165,s=1.0,upper=True,column=True,ceramic=True,disc_on=True,lid=False,water_up=0,tapon=True,lower=True,pour=False,ringmid=False):
    """by = bottom of base. dims scaled by s"""
    g=f'<g transform="translate({f(cx)},{f(by)}) scale({s}) translate({-cx},{-by})">'
    ry=11
    # base
    g+=base(cx,by-26,by,48,58,ry)
    if lower:
        yb=by-26; yt=yb-52
        g+=tank(cx,yt,yb,48,ry)
        if column:
            g+=cylinder(cx,yt+6,yb-6,17,5)
        if disc_on:
            g+=disc(cx,yb-4,30,8,5)
    if tapon: g+=tap(cx+44,by-40,1.0)
    if upper:
        yb2=by-26-52-2; yt2=yb2-62
        g+=tank(cx,yt2,yb2,48,ry,water=water_up if water_up else None)
        if lid or ringmid: g+=ring(cx,yb2+1,51,ry,'#8A97AE',3)
        if ceramic: g+=dome(cx,yb2-8,18,24,True,False)
        if lid: g+=ell(cx,yt2-3,50,ry+1,'#fff',INK)+path(f'M{cx-8},{yt2-9} L{cx+8},{yt2-9}','none',INK,2)
    return g+'</g>'
