import subprocess, json
from PIL import Image
import ds
R='/home/rodrigo/.openclaw/workspace/arara_social/semana1/recortes/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
TH=dict(ink='#081226',acc='#2457E6',hl='#FFFFFF',under='#F2B600',ctaacc='#1F4FD6')
EXTRA='''.ds-nav{background:#fff}
.qb{display:flex;align-items:center;gap:22px;background:#fff;border-radius:44px;height:88px;padding:0 36px 0 15px;font-weight:900;font-size:44px;color:#081226;border-bottom:8px solid rgba(8,18,38,.16);box-shadow:0 12px 22px rgba(8,18,38,.14);margin-bottom:16px;width:780px;white-space:nowrap}
.qb .l{flex:none;width:58px;height:58px;border-radius:50%;background:#081226;color:#fff;display:flex;align-items:center;justify-content:center;font-size:32px}
.qb.ok{background:#2FBF71;color:#fff;border-bottom-color:#1C8F51}.qb.ok .l{background:#fff;color:#1C8F51}
.qb.off{opacity:.5}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;width:952px;margin-bottom:10px}
.grid .ds-card{padding:20px 28px 22px}.grid .ct{font-size:38px!important}
'''
def qb(l,t,cls=''): return f'<div class="qb {cls}"><span class="l">{l}</span>{t}</div>'
def opts(ok=None):
    o=[('A','I work with sales'),('B','I work in sales'),('C','I work on sales')]
    return ''.join(qb(l,t,('' if ok is None else ('ok' if l==ok else 'off'))) for l,t in o)
def bgpage(rara,flip,sc,bot=1292):
    im=Image.open(R+rara); w,h=im.size; bb=im.getbbox(); W=int(w*sc); Hh=int(h*sc); bbw=(bb[2]-bb[0])*sc
    x=int(540-(bb[0]*sc+bbw/2)) if not flip else int(540-((w-bb[2])*sc+bbw/2)); y=int(bot-bb[3]*sc); top=y+int(bb[1]*sc)
    fl='transform:scaleX(-1);' if flip else ''
    bg=('<div style="position:absolute;inset:0;background:linear-gradient(180deg,#FFDF6B 0%,#FFCF3D 55%,#FFC42B 100%)"></div>'
        '<div style="position:absolute;left:-160px;top:620px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.35),rgba(255,255,255,0) 70%)"></div>'
        '<div style="position:absolute;left:620px;top:420px;width:560px;height:560px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.30),rgba(255,255,255,0) 70%)"></div>'
        '<div style="position:absolute;left:0;top:1150px;width:1080px;height:200px;background:linear-gradient(180deg,#E8A800,#D69A00);border-top:6px solid rgba(255,255,255,.35)"></div>'
        f'<img src="file://{R}{rara}" style="position:absolute;z-index:3;left:{x}px;top:{y}px;width:{W}px;height:{Hh}px;{fl}">')
    return bg,top
LB=ds.label('Quiz da Rara')
def card4():
    c=lambda b,t: ds.card(t,'',ds.badge(b))
    return '<div class="grid">'+c('Espanhol','Trabajo en ventas')+c('Francês','Je travaille dans la vente')+c('Italiano','Lavoro nelle vendite')+c('Alemão','Ich arbeite im Vertrieb')+'</div>'
S=[('G07_cx.png',False,.58,ds.zone(LB,ds.title('Como se diz <span class="hl">trabalho com vendas</span> em inglês?'),opts(),ds.sub('Escolhe uma letra e comenta antes de arrastar'))+ds.nav()),
('G01_cx.png',False,.62,ds.zone(LB,ds.title('A certa é a <span class="hl">B</span>, I work in sales'),opts('B'),ds.sub('Pra falar da sua área, o inglês usa in, e não with'))+ds.nav()),
('G02_cx.png',False,.8,ds.zone(LB,ds.title('Pra falar do seu <span class="hl">cargo</span>, use as'),ds.card('I work as a designer','eu trabalho como designer'))+ds.nav()),
('G06_cx.png',False,.8,ds.zone(LB,ds.title('E o <span class="hl">with</span> fica pras pessoas com quem você trabalha'),ds.card('I work with clients','eu trabalho com clientes'))+ds.nav()),
('G07_cx.png',True,.46,ds.zone(LB,ds.title('Nos outros idiomas, a área também tem a <span class="hl">sua palavrinha</span>',small=True),card4())+ds.nav()),
('G09_cx.png',False,.8,ds.zone(LB,ds.punch('Bora de novo?'),ds.sub('Errou a letra? Faz parte, porque o português engana mesmo'),ds.cta('<b>Comenta</b> a sua área em inglês',ds.MSG)))]
for i,(rara,flip,sc,body) in enumerate(S,1):
    bg,top=bgpage(rara,flip,sc)
    open(H+f'quiz-rara-1-{i}.html','w').write(ds.doc(TH,bg,body,extra_css=EXTRA))
    r=subprocess.run(['node',H+'render_a.mjs',H+f'quiz-rara-1-{i}.html',O+f'quiz-rara-1-{i}.jpg','1080','1350'],capture_output=True,text=True)
    z=json.loads(r.stdout.strip().splitlines()[-1])['zone'] if r.stdout.strip() else None
    print(i,'rara_top',top,'zona',z,'folga',(top-z[3]) if z else None,r.stderr[:100])
