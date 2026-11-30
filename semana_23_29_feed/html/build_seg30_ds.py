import subprocess, json
from PIL import Image
import ds
R='/home/rodrigo/.openclaw/workspace/arara_social/semana1/recortes/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
TH=dict(ink='#FFFFFF',acc='#FFC83D',hl='#FFC83D',under='#DCEBFF',hltext=1,sub='#EAF1FF')
SC=0.66; BOT=1292
IC={'mic':'<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/>',
'target':'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
'kb':'<path d="M10 8h.01"/><path d="M12 12h.01"/><path d="M14 8h.01"/><path d="M16 12h.01"/><path d="M18 8h.01"/><path d="M6 8h.01"/><path d="M7 16h10"/><path d="M8 12h.01"/><rect width="20" height="16" x="2" y="4" rx="2"/>',
'slow':'<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
'msg':'<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
'lang':'<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>'}
def ic(n): return f'<svg viewBox="0 0 24 24">{IC[n]}</svg>'
def bgpage(rara,flip):
    im=Image.open(R+rara); w,h=im.size; bb=im.getbbox(); W=int(w*SC); Hh=int(h*SC); bbw=(bb[2]-bb[0])*SC
    x=int(540-(bb[0]*SC+bbw/2)) if not flip else int(540-((w-bb[2])*SC+bbw/2)); y=int(BOT-bb[3]*SC); top=y+int(bb[1]*SC)
    fl='transform:scaleX(-1);' if flip else ''
    bg=('<div style="position:absolute;inset:0;background:linear-gradient(180deg,#3F73F2 0%,#2457E6 55%,#1F4FD6 100%)"></div>'
        '<div style="position:absolute;left:-160px;top:560px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.20),rgba(255,255,255,0) 70%)"></div>'
        '<div style="position:absolute;left:620px;top:380px;width:560px;height:560px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.20),rgba(255,255,255,0) 70%)"></div>'
        '<div style="position:absolute;left:0;top:1150px;width:1080px;height:200px;background:linear-gradient(180deg,#1B43B8,#17399B);border-top:6px solid rgba(255,255,255,.22)"></div>'
        f'<img src="file://{R}{rara}" style="position:absolute;z-index:3;left:{x}px;top:{y}px;width:{W}px;height:{Hh}px;{fl}">')
    return bg,top
LB=ds.label('Como funciona')
def chips(*items): return '<div style="display:flex;flex-wrap:wrap;gap:12px;max-width:940px">'+''.join(ds.chip(t,ic(i)) for t,i in items)+'</div>'
objs=chips(('entrevista','target'),('trabalho','kb'),('viagem','lang'),('morar fora','msg'),('fazer amigos','mic'),('outra cultura','slow'))
S=[('G07_cx.png',False,ds.zone(LB,ds.title('Uma trilha feita pro <span class="hl">seu objetivo</span>'),ds.sub('Cada pessoa aprende um idioma por um motivo, por isso cada trilha começa de um jeito'))+ds.nav()),
('G06_cx.png',False,ds.zone(LB,ds.title('Primeiro, você conta <span class="hl">por que</span> quer aprender'),ds.sub('Pode ser uma destas razões, ou outra que seja só sua'),objs)+ds.nav()),
('G02_cx.png',False,ds.zone(LB,ds.title('Depois, você faz um <span class="hl">teste curto</span> de nível'),ds.sub('Assim as conversas começam no ponto certo, sem ficar fáceis nem difíceis demais'))+ds.nav()),
('G01_cx.png',False,ds.zone(LB,ds.title('Aí a Arara monta a <span class="hl">sua trilha</span>'),ds.sub('Ela parte do seu cargo ou objetivo e vai do básico ao avançado, com revisões no caminho'))+ds.nav()),
('G07_cx.png',True,ds.zone(LB,ds.title('Quer ir além? Envie o <span class="hl">seu currículo</span>'),ds.sub('Com ele ou com o seu perfil profissional, a Arara sugere conversas pro dia a dia do seu trabalho'))+ds.nav()),
('G06_cx.png',True,ds.zone(LB,ds.title('E cada idioma tem a <span class="hl">sua própria</span> trilha'),ds.sub('Você troca de idioma quando quiser, sem perder o progresso'),ds.cta('<b>Salva</b> pra lembrar como funciona quando o app chegar',ds.SAVE)))]
for i,(rara,flip,body) in enumerate(S,1):
    bg,top=bgpage(rara,flip)
    open(H+f'como-funciona-2-{i}.html','w').write(ds.doc(TH,bg,body))
    r=subprocess.run(['node',H+'render_a.mjs',H+f'como-funciona-2-{i}.html',O+f'como-funciona-2-{i}.jpg','1080','1350'],capture_output=True,text=True)
    z=json.loads(r.stdout.strip().splitlines()[-1])['zone'] if r.stdout.strip() else None
    print(i,'rara_top',top,'zona',z,'folga',(top-z[3]) if z else None,r.stderr[:100])
