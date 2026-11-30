import subprocess, json, sys
from PIL import Image
import ds
G='/home/rodrigo/.openclaw/workspace/arara_social/semana_30_06_gen/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
MUD=sys.argv[1] if len(sys.argv)>1 else 'sab_mudanca.jpg'
TH=dict(ink='#FFFFFF',acc='#FFC83D',hl='#FFC83D',under='#BFD0FF',hltext=1,sub='#EAF1FF',ctaacc='#FFC83D')
WASH='<div style="position:absolute;left:0;top:0;width:1080px;height:760px;background:linear-gradient(180deg,rgba(8,16,48,.88),rgba(8,16,48,.62) 60%,rgba(8,16,48,0))"></div>'
EXTRA='''.qb{display:flex;align-items:center;gap:20px;background:#fff;border-radius:46px;min-height:92px;padding:12px 34px 12px 14px;font-weight:900;font-size:35px;line-height:1.15;color:#081226;border-bottom:8px solid rgba(8,18,38,.22);box-shadow:0 12px 22px rgba(0,0,0,.25);margin-bottom:14px;width:952px}
.qb .l{flex:none;width:62px;height:62px;border-radius:50%;background:#2457E6;color:#fff;display:flex;align-items:center;justify-content:center;font-size:34px}
'''
def prep(n,src):
    im=Image.open(G+src).convert('RGB').resize((1080,1350),Image.LANCZOS); p=G+f'bg_sab_{n}.jpg'; im.save(p,quality=93); return p
LB=ds.label('Teste da Rara')
def qb(l,t): return f'<div class="qb"><span class="l">{l}</span><span>{t}</span></div>'
opts=''.join(qb(l,t) for l,t in [('A','Tenho uma entrevista marcada e quero chegar sem travar'),('B','Quero falar sem travar nas reuniões do trabalho'),('C','Quero viajar e me virar sozinho'),('D','Penso em morar fora um dia')])
def res(n,src,tt,st): return (n,prep(n,src),ds.zone(LB,ds.title(tt),ds.sub(st))+ds.nav())
S=[(1,prep(1,'sab_capa_v2.jpg'),ds.zone(LB,ds.title('Qual é a <span class="hl">sua trilha</span>?'),ds.sub('Escolhe a frase que mais parece com você e descobre por onde começar'))+ds.nav()),
(2,prep(2,'sab_capa_v2.jpg'),ds.zone(LB,ds.title('Qual destas frases é a sua?',small=True),opts)+ds.nav()),
res(3,'sab_entrevista.jpg','A, trilha da <span class="hl">entrevista</span>','Você treina as perguntas em voz alta antes do grande dia'),
res(4,'sab_trabalho.jpg','B, trilha do <span class="hl">trabalho</span>','As conversas seguem a sua área e o seu cargo'),
res(5,'sab_viagem.jpg','C, trilha da <span class="hl">viagem</span>','Você treina pedir, perguntar e se virar longe de casa'),
res(6,MUD,'D, trilha de <span class="hl">morar fora</span>','Mercado, médico, aluguel e a vida real em outro país'),
(7,prep(7,'sab_capa_v2.jpg'),ds.zone(LB,ds.title('No app, você escolhe o <span class="hl">objetivo</span> e a Arara monta a trilha a partir dele',small=True),ds.cta('<b>Comenta</b> a sua letra',ds.MSG)))]
for n,bg,body in S:
    k=f'teste-rara-1-{n}'
    open(H+k+'.html','w').write(ds.doc(TH,bg,WASH+body,extra_css=EXTRA))
    r=subprocess.run(['node',H+'render_a.mjs',H+k+'.html',O+k+'.jpg','1080','1350'],capture_output=True,text=True)
    print(n,r.stdout.strip()[-170:],r.stderr[:100])
