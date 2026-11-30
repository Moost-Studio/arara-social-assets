import subprocess, json
from PIL import Image
import ds
G='/home/rodrigo/.openclaw/workspace/arara_social/semana_30_06_gen/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
TH=dict(ink='#081226',acc='#FFC83D',hl='#FFC83D',under='#B9CCF2')
def prep(n,src):
    im=Image.open(G+src).convert('RGB'); w,h=im.size; t=1080/1350
    # recorta para 4:5 sem distorcer
    nw=int(h*0.8); L=(w-nw)//2; im=im.crop((L,0,L+nw,h)).resize((1080,1350),Image.LANCZOS)
    p=G+f'bg_m3_{n}.jpg'; im.save(p,quality=93); return p
import numpy as np
def head(p):
    a=np.array(Image.open(p).convert('RGB')).astype(int)[200:700,0:560]
    m=(a[...,2]>170)&(a[...,0]<70)&(a[...,1]<140)
    ys,xs=np.where(m); y=ys.min(); return int(np.median(xs[ys<y+8])),y+200
LB=ds.label('Mico da Rara')
cover=('<div style="position:absolute;inset:0;background:linear-gradient(165deg,#FF8A78 0%,#FF6B57 55%,#F25744 100%)"></div>'
 f'<div style="position:absolute;left:300px;top:430px;width:640px;height:800px;border-radius:40px;overflow:hidden;border-bottom:16px solid #B9CCF2;box-shadow:0 26px 48px rgba(0,0,0,.32);transform:rotate(2deg);z-index:3"><img src="file://{prep(0,"t3q1_rabo_v2.jpg")}" style="width:640px;height:800px;object-fit:cover"></div>')
S=[(1,cover+ds.zone(LB,ds.title('Calma na <span class="hl">entrevista</span>'),ds.sub('A minha primeira entrevista de emprego em inglês'))+ds.nav(),THd:=TH)]
THW=dict(ink='#FFFFFF',acc='#FFC83D',hl='#FFC83D',under='#B9CCF2',hltext=1)
p1=prep(1,'t3q1_rabo_v2.jpg'); p2=prep(2,'t3q2_rabo.jpg'); p3=prep(3,'t3q3_rabo.jpg'); p4=prep(4,'t3q4_rabo_v2.jpg')
x2,y2=head(p2); x3,y3=head(p3)
S=[(1,None,cover+ds.zone(LB,ds.title('Calma na <span class="hl">entrevista</span>'),ds.sub('A minha primeira entrevista de emprego em inglês'))+ds.nav(),TH),
(2,p1,ds.caption('Faltavam cinco minutos pra entrevista, e eu já estava <b>suando</b>')+ds.nav(),TH),
(3,p2,ds.fala('E se perguntarem os meus pontos fracos?',idx=0,hx=x2,cy=y2,top_min=150)+ds.nav(),TH),
(4,p3,ds.fala('Respira e solta o bico. Você treinou isso a semana toda',idx=1,hx=x3+170,cy=y3,top_min=150)+ds.nav(),TH),
(5,p4,ds.caption('Funcionou tão bem que eu quase <b>dormi</b> na sala de espera'),TH)]
for n,bg,body,th in S:
    k=f'mico-t3-{n}'
    open(H+k+'.html','w').write(ds.doc(th,bg,body))
    r=subprocess.run(['node',H+'render_a.mjs',H+k+'.html',O+k+'.jpg','1080','1350'],capture_output=True,text=True)
    print(n,r.stdout.strip()[-130:],r.stderr[:120])
