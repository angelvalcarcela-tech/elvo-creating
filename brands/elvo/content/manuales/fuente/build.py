import sys,json,re; sys.path.insert(0,'.')
from draw import *
from scenes import sc
S_=json.load(open('svgs.json'))
def LOGO(color,w=110):
    s=re.sub(r'color:#[0-9A-Fa-f]{6}',f'color:{color}',S_[0],count=1)
    return re.sub(r'width:\d+px;height:[\d.]+px',f'width:{w}px;height:{w*0.3714:.0f}px',s)
NAVY='#010A21'
fonts=''.join(f"@font-face{{font-family:I;font-weight:{w};src:url(inter-latin-{w}-normal.woff2)}}" for w in (200,300,400,500,600,700))
css=fonts+'''
@page{size:11in 8.5in;margin:0}*{margin:0;padding:0;box-sizing:border-box}body{font-family:I,sans-serif;color:#22304F;-webkit-font-smoothing:antialiased}
.pg{width:1056px;height:816px;position:relative;overflow:hidden;page-break-after:always;background:#fff}.ab{position:absolute}
.cell{position:absolute;width:318px;height:170px}
.tab{position:absolute;left:0;top:0;width:34px;height:42px;color:#fff;font-weight:700;font-size:22px;display:flex;align-items:flex-start;justify-content:center;padding-top:6px;clip-path:polygon(0 0,100% 0,100% 100%,50% 84%,0 100%)}
.wave{position:absolute;left:0;top:0;width:100%;height:5px;border-radius:3px}
.txt{position:absolute;left:46px;top:8px;width:268px;font-size:11.6px;line-height:1.38;color:#2A3750}
.ill{position:absolute;left:30px;top:52px;width:260px;height:122px}
h1{font-weight:700}
.sec{background:#1B2A6B;color:#fff;border-radius:3px;height:24px;display:flex;align-items:center;padding-left:34px;font-weight:600;font-size:12.5px;position:relative}
.sec svg{position:absolute;left:8px;top:5px}
.body{font-size:10.9px;line-height:1.4;color:#2A3750}.body b{color:#010A21;font-weight:600}
.body li{list-style:none;padding-left:10px;position:relative;margin-bottom:1.5px}.body li:before{content:"›";position:absolute;left:0;color:#3355FF;font-weight:700}
.rec{display:flex;gap:9px;align-items:flex-start;margin-bottom:6px;font-size:10.4px;line-height:1.34}.rec i{flex:none;width:19px;height:19px;border-radius:50%;background:#3355FF;color:#fff;font-style:normal;font-weight:700;font-size:10.5px;display:flex;align-items:center;justify-content:center}
'''
cols=['#9EBACE','#8FB0D4','#7FA5DA','#6F9ADF','#5F8DE4','#4F80E8','#4170EC','#3355FF','#2C47D6','#2538AD','#1B2A82','#0B1650']
steps=[
 "Destapa la caja y sumerge durante 12 horas, en un recipiente con agua limpia, la cerámica, el cilindro y el disco de piedras.",
 "Cuando se cumpla el tiempo, saca las piezas y prepárate para la instalación.",
 "Lava con agua y jabón los tanques superior e inferior, la tapa, los anillos y la base. Ubica la base en un lugar estable.",
 "Toma la llave y desenrosca la perilla. Coloca el primer empaque en la llave.",
 "Introduce la llave en el orificio del tanque inferior, coloca el segundo empaque entre el tanque y la llave, y enrosca la perilla.",
 "Coloca el tanque inferior sobre la base y pon el disco de piedras dentro del tanque inferior.",
 "Enrosca el anillo medio al cilindro multicapas y colócalo sobre el disco, dentro del tanque inferior.",
 "Toma la cerámica y coloca su empaque.",
 "Inserta la cerámica con el empaque en el orificio del tanque superior.",
 "Ajusta bien la tuerca hasta fijar la cerámica.",
 "Encaja el tanque superior sobre el inferior. Vierte agua en el tanque superior; una vez filtrada, descarta esta primera agua.",
 "Vuelve a llenar el tanque superior, colócale la tapa y espera a que se filtre. ¡Listo! Disfruta tu agua pura."]
def cell(i):
    col=i//4; row=i%4
    x=36+col*342; y=86+row*172
    c=cols[i]
    lines=-(-len(steps[i])//47); it=12+lines*16.5
    return f'<div class="cell" style="left:{x}px;top:{y}px"><div class="wave" style="background:linear-gradient(90deg,{c},{c}55)"></div><div class="tab" style="background:{c}">{i+1}</div><div class="txt">{steps[i]}</div><div class="ill" style="top:{it:.0f}px;height:{166-it:.0f}px">{sc[i+1]}</div></div>'
p1=f'''<section class="pg">
<div class="ab" style="left:36px;top:26px">{LOGO('#5891CB',112)}</div>
<h1 class="ab" style="left:200px;top:28px;font-size:30px;letter-spacing:-.02em;color:#1B2A6B;font-weight:600">Instalación del <span style="color:#3355FF">Alivio 22 litros</span></h1>
<div class="ab" style="right:36px;top:40px;font-size:11px;color:#7C8AA0;text-align:right">Purificador por gravedad · sin electricidad</div>
{''.join(cell(i) for i in range(12))}
<div class="ab" style="left:36px;right:36px;bottom:14px;font-size:9.5px;color:#7C8AA0;display:flex;justify-content:space-between"><span>elvo· · Manual de uso · Alivio 22 L</span><span>www.elvo.pe · @elvo_filtros · WhatsApp 929 190 100</span></div>
</section>'''
# ---- page 2
def icon(kind):
    st='stroke="#3355FF" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    inner={'bolt':'<path d="M22 8 L14 24 H21 L18 36 L28 19 H21 Z"/><path d="M10 38 L38 10"/>','drop':'<path d="M24 8 C24 8 12 22 12 30 a12 12 0 0 0 24 0 C36 22 24 8 24 8Z"/>','ph':'<path d="M19 8 H29 M21 8 V22 L13 36 a4 4 0 0 0 4 6 H31 a4 4 0 0 0 4 -6 L27 22 V8"/><path d="M17 31 H31"/>'}[kind]
    return f'<svg viewBox="0 0 48 48" width="50" height="50"><circle cx="24" cy="24" r="22" fill="#fff" stroke="#9EBACE" stroke-width="1.6"/><g {st}>{inner}</g></svg>'
def sec_icon(): return '<svg width="20" height="14" viewBox="0 0 20 14"><path d="M1 3 L5 11 L10 3 L15 11 L19 3" fill="none" stroke="#9EBACE" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def section(title,photo,pw,ph,body,top,h):
    img=f'<img src="{photo}" style="position:absolute;left:0;top:30px;width:{pw}px;height:{ph}px;object-fit:contain">' if photo else ''
    left=pw+10 if photo else 0
    return f'<div class="ab" style="left:362px;top:{top}px;width:330px;height:{h}px"><div class="sec">{sec_icon()}{title}</div>{img}<div class="body" style="position:absolute;left:{left}px;top:32px;right:0">{body}</div></div>'
# exploded diagram
dg=f'<svg viewBox="0 0 330 290" style="width:100%;height:100%">'
dg+=shadow(95,254,70,7)
dg+=unit(95,252,1.35,upper=True,column=True,ceramic=True,lid=True,ringmid=True)
labels=[('Tapa',(95,58),30),('Tanque superior',(152,92),62),('Cerámica',(100,118),94),('Anillo medio',(150,143),126),('Tanque inferior',(158,168),158),('Cilindro multicapas',(96,180),190),('Disco de piedras',(112,207),220),('Llave',(166,204),250),('Base del filtro',(140,236),278)]
for t,(px,py),ly in labels:
    dg+=f'<line x1="{px}" y1="{py}" x2="212" y2="{ly}" stroke="#9EBACE" stroke-width="1" stroke-dasharray="2.5 2.5"/><circle cx="{px}" cy="{py}" r="3" fill="#fff" stroke="#3355FF" stroke-width="1.6"/>'
    dg+=f'<text x="218" y="{ly+4}" font-family="I" font-size="11" font-weight="500" fill="#22304F">{t}</text>'
dg+='</svg>'
rec=[('A','No uses agua caliente: daña las piezas del filtro.'),('B','No llenes el tanque superior si el tanque inferior ya está lleno: el agua se desbordará.'),('C','Evita el sol directo: pueden crecer algas en su interior.'),('D','Descarta siempre el primer llenado antes de usar el agua.'),('E','Se llena con una jarra y funciona con agua de tanque o cisterna. No necesita electricidad ni conexión al caño.'),('F','Colócalo sobre una superficie estable y limpia.')]
recs=''.join(f'<div class="rec"><i>{a}</i><span>{t}</span></div>' for a,t in rec)
p2=f'''<section class="pg" style="background:#fff">
<div class="ab" style="left:0;top:0;width:340px;height:816px;background:linear-gradient(180deg,#D4E3F3,#E8F0F9);border-radius:0 120px 0 0"></div>
<div class="ab" style="left:30px;top:30px">{LOGO('#1B2A6B',130)}</div>
<div class="ab" style="left:30px;top:92px;width:290px"><div style="font-size:22px;font-weight:300;color:#1B2A6B;line-height:1.15">Purificador de agua</div><div style="font-size:44px;font-weight:600;letter-spacing:-.03em;color:#1B2A6B;line-height:1.05">Alivio</div><div style="font-size:19px;font-weight:300;color:#3355FF;margin-top:2px">Capacidad 22 litros</div></div>
<img src="cover22.jpg" class="ab" style="left:36px;top:218px;width:268px;height:268px;border-radius:18px;object-fit:cover">
<div class="ab" style="left:30px;top:508px;width:290px;display:flex;justify-content:space-between;text-align:center;font-size:11px;font-weight:600;color:#3355FF">
 <div style="width:92px">{icon('bolt')}<div style="margin-top:4px">Sin<br>electricidad</div></div><div style="width:92px">{icon('drop')}<div style="margin-top:4px">Filtra por<br>gravedad</div></div><div style="width:92px">{icon('ph')}<div style="margin-top:4px">Medidor<br>de pH incluido</div></div></div>
<div class="ab" style="left:30px;top:630px;width:290px;font-size:10.4px;line-height:1.5;color:#2A3750"><b style="color:#1B2A6B">Medidas (alto × largo × ancho):</b> 61 × 35 × 23,5 cm<br><b style="color:#1B2A6B">En la caja:</b> equipo, filtro cerámico, cilindro multicapas, disco de piedra mineral, gotas de pH y manual.</div>
<div class="ab" style="left:30px;bottom:30px;width:290px;font-size:10px;line-height:1.55;color:#2A3750">elvo· es una marca de Inversiones Gad S.A.C.<br><b style="font-size:13px;color:#1B2A6B">www.elvo.pe</b><br>@elvo_filtros · WhatsApp 929 190 100</div>
{section('Filtro cerámico','p_dome.png',52,52,'<b>Retiene sedimentos y partículas</b> del agua.<br><b>Mantenimiento:</b><ul><li>Límpialo con agua y una esponja suave, con movimientos circulares.</li><li>Cámbialo si se tapa o el agua ya no se filtra.</li></ul>',24,118)}
{section('Cilindro multicapas','p_cyl.png',42,60,'<ul><li><b>Carbón activado y de plata:</b> reduce cloro, olores y mal sabor.</li><li><b>Arena de sílice:</b> retiene partículas finas.</li><li><b>Zeolita:</b> ayuda a retener impurezas disueltas.</li><li><b>Arena mineral:</b> ayuda a equilibrar el pH.</li><li>Incluye también la etapa WMSM-300.</li></ul><b>Mantenimiento:</b> se cambia junto con el kit, cada 10.000 litros o 1 año.',158,160)}
{section('Disco de piedra mineral','p_disc.png',62,42,'<b>Aporta minerales</b> al agua.<br><b>Mantenimiento:</b> se cambia junto con el kit de filtros.',334,84)}
{section('Llave',None,0,0,'Para servir tu agua. Revisa que los empaques estén bien colocados y la perilla bien ajustada para que no gotee.',434,70)}
{section('Medidor de pH','ph.jpg',66,62,'Con las <b>gotas de pH</b> incluidas puedes medir tu agua: pon una gota en un vaso con agua y compara el color.',520,92)}
<div class="ab" style="left:362px;top:640px;width:330px;font-size:10.6px;line-height:1.45;color:#2A3750"><b style="color:#1B2A6B">Garantía de 6 meses y 30 días de prueba.</b> Conserva tu boleta o factura.</div>
<div class="ab" style="left:362px;top:690px;width:330px;height:100px;background:#1B2A6B;border-radius:10px;color:#fff"><div class="ab" style="left:14px;top:14px;width:72px;height:72px;background:#fff;padding:5px;border-radius:4px"><div style="width:100%;height:100%;background:url(qr_wa.png) 0 0/100% 100%"></div></div><div class="ab" style="left:100px;top:16px;right:12px"><div style="font-size:9.5px;letter-spacing:.2em;color:#9EBACE;font-weight:600">¿DUDAS?</div><div style="font-size:15px;font-weight:600;margin-top:4px;line-height:1.2">Escríbenos por WhatsApp</div><div style="font-size:19px;font-weight:300;margin-top:4px;letter-spacing:-.01em">929 190 100</div></div></div>
<div class="ab" style="left:716px;top:6px;width:330px;height:290px">{dg}</div>
<div class="ab" style="left:704px;top:306px;width:352px;height:510px;background:#DDEBF3;border-radius:80px 0 0 0"></div>
<div class="ab" style="left:728px;top:326px;width:300px"><div style="font-size:19px;font-weight:600;color:#1B2A6B;margin-bottom:10px">Recomendaciones:</div>{recs}
<div style="font-size:15px;font-weight:600;color:#1B2A6B;margin:12px 0 6px">Vida útil de los repuestos</div>
<div style="font-size:10.4px;line-height:1.4"><b>¿Cuándo debo cambiar los filtros?</b><br>A) La cerámica se tapa.<br>B) El agua ya no se filtra.<br><b style="display:block;margin-top:6px">¿Cuál es su vida útil?</b>Cada kit rinde hasta 10.000 litros o 1 año, lo que ocurra primero. El equipo ya trae su primer kit.<br><b style="display:block;margin-top:6px">¿Qué incluye el kit de repuesto?</b>Filtro cerámico, filtro multicapas y filtro mineralizador. Se vende aparte: pídelo por WhatsApp 929 190 100.</div></div>
</section>'''
open('manual.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>{DEFS}{p1}{p2}')
