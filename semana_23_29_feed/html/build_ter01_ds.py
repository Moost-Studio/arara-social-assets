import subprocess, json, numpy as np
from PIL import Image
import ds
G='/home/rodrigo/.openclaw/workspace/arara_social/semana_30_06_gen/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
TH=dict(ink='#3A1620',acc='#FFC83D',hl='#FFD25E',under='#F2C9D2',ctaacc='#C81E3A')
WASH='<div style="position:absolute;left:0;top:0;width:1080px;height:680px;background:linear-gradient(180deg,rgba(255,236,240,.94),rgba(255,236,240,.82) 55%,rgba(255,236,240,0));z-index:1"></div>'
def prep(n,src):
    im=Image.open(G+src).convert('RGB').resize((1080,1350),Image.LANCZOS); p=G+f'bg_ter_{n}.jpg'; im.save(p,quality=93); return p
def crest(p):
    a=np.array(Image.open(p).convert('RGB')).astype(int)[780:1150,380:900]
    m=(a[...,2]>170)&(a[...,0]<70)&(a[...,1]<140)
    ys,xs=np.where(m); y=ys.min(); x=int(np.median(xs[ys<y+8]))+380; return x,y+780
LB=ds.label('Rara pelo mundo')
def frase(n,src,uso,jp,ro,tr,ap):
    p=prep(n,src); x,y=crest(p)
    main=f'<div style="font-family:JP,Nunito;font-size:1.1em;line-height:1.15;white-space:nowrap">{jp}</div><div style="font-size:.52em;line-height:1.2;color:#C81E3A;font-weight:900;margin-top:3px">{ro}</div><div style="font-size:.8em;margin-top:2px">{tr}</div>'
    return (n,p,ds.zone(LB,ds.status(uso))+ds.fala(main,ap,idx=n,hx=x,cy=y,top_min=150,extra_main_css='font-size:50px')+ds.nav())
S=[]
p1=prep(1,'ter_base_v4.jpg')
S.append((1,p1,ds.zone(LB,ds.title('O Japão abriu o visto de <span class="hl">férias-trabalho</span> pra brasileiros'),ds.sub('Os pedidos começam hoje, e eu já separei três frases pra primeira semana por lá'))+ds.nav()))
p2=prep(2,'ter_base_v4.jpg')
S.append((2,p2,ds.zone(LB,ds.title('Quem tem de 18 a 30 anos já pode pedir',small=True),ds.card('O visto é gratuito e permite ficar até 1 ano no Japão','O objetivo principal são as férias, e o trabalho serve pra ajudar nos custos da viagem'),'<div class="gap" style="--g:18px"></div>'+ds.sub('As regras completas estão no site da Embaixada do Japão no Brasil'))+ds.nav()))
S.append(frase(3,'ter_v4_s3.jpg','Você vai ouvir em toda loja','いらっしゃいませ','irasshaimase','Seja bem-vindo','Não precisa responder nada'))
S.append(frase(4,'ter_v4_s4.jpg','Quando todo mundo fala rápido','すみません、もう一度お願いします','sumimasen, mou ichido onegaishimasu','Desculpa, pode repetir, por favor?','Essa salva o primeiro dia de trabalho'))
S.append(frase(5,'ter_v4_s5.jpg','Pra pedir um pouco de paciência','日本語を勉強しています','nihongo o benkyou shite imasu','Estou estudando japonês','Um jeito simpático de pedir calma'))
p6=prep(6,'ter_base_v4.jpg')
S.append((6,p6,'<style>.ds-punch{color:#C81E3A !important}</style>'+ds.zone(LB,ds.punch('Bora de novo?'),ds.sub('Repete as três frases em voz alta, porque é assim que elas grudam'),ds.cta('<b>Salva</b> pra treinar antes de pedir o seu visto',ds.SAVE))))
for n,bg,body in S:
    k=f'rara-japao-visto-{n}'
    open(H+k+'.html','w').write(ds.doc(TH,bg,WASH+body))
    r=subprocess.run(['node',H+'render_a.mjs',H+k+'.html',O+k+'.jpg','1080','1350'],capture_output=True,text=True)
    print(n,r.stdout.strip()[-150:],r.stderr[:100])
