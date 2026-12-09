import subprocess, json, numpy as np
from PIL import Image
import ds
G='/home/rodrigo/.openclaw/workspace/arara_social/semana_30_06_gen/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
TH=dict(ink='#FFFFFF',acc='#FFC83D',hl='#FFC83D',under='#F4C6C0',hltext=1,sub='#FFEDE8',ctaacc='#FFC83D')
WASH='<div style="position:absolute;left:0;top:0;width:1080px;height:700px;background:linear-gradient(180deg,rgba(30,6,8,.92),rgba(30,6,8,.66) 62%,rgba(30,6,8,0));z-index:1"></div>'
BOX=(560,1000,200,880)  # y0,y1,x0,x1 no quadro 1080x1350: regiao do topete da Rara
import subprocess as _sp
def prep(n,src):
    p=G+f'bg_qua_{n}.jpg'
    _sp.run(['python3',G+'_escala/corte.py',G+'_escala/'+src,p,'1080','1350','0.40','0.07'],check=True,capture_output=True); return p
def crest(p):
    a=np.array(Image.open(p).convert('RGB')).astype(int)
    y0,y1,x0,x1=BOX; r=a[y0:y1,x0:x1]
    m=(r[...,2]>170)&(r[...,0]<70)&(r[...,1]<140)
    ys,xs=np.where(m); y=ys.min(); x=int(np.median(xs[ys<y+8]))+x0; return x,y+y0
LB=ds.label('Rara pelo mundo')
def frase(n,src,badge,zh,pin,pt,apoio,extra=''):
    p=prep(n,src); x,y=crest(p); print('crest',n,x,y)
    main=(f'<div style="font-family:NSC,Nunito;font-size:1.15em;line-height:1.15;white-space:nowrap">{zh}</div>'
          f'<div style="font-size:.52em;line-height:1.2;color:#C81E3A;font-weight:900;margin-top:3px">{pin}</div>'
          f'<div style="font-size:.8em;margin-top:2px">{pt}</div>')
    top=ds.zone(LB,ds.badge(badge) if badge else '',*( [extra] if extra else []))
    return (n,p,top+ds.fala(main,apoio,idx=n,hx=x,cy=y,top_min=190,extra_main_css='font-size:50px'))
S=[]
p1=prep(1,'china_recorte_int.jpg')
S.append((1,p1,ds.zone(LB,ds.title('Brasileiro pode ir pra China <span class="hl">sem visto</span> até 2028'),ds.sub('A isenção foi prorrogada, e eu já separei três frases pra primeira viagem'))+ds.nav()))
p2=prep(2,'china_recorte_int.jpg')
S.append((2,p2,ds.zone(LB,ds.title('Vale pra viagens de até <span class="hl">30 dias</span>',small=True),ds.card('Brasil e China prorrogaram a isenção de visto até 31 de dezembro de 2028, e ela vale nos dois sentidos'),'<div class="gap" style="--g:18px"></div>'+ds.sub('As regras completas estão na nota oficial do Itamaraty e do Ministério do Turismo'))+ds.nav()))
s3=frase(3,'china_int_p3b.jpg','Mandarim','这个多少钱？','jêga duôchao tchién','quanto custa isso?','Na barraquinha de comida, essa é a primeira frase que você vai usar')
S.append((s3[0],s3[1],s3[2]+ds.nav()))
s4=frase(4,'china_int_p4.jpg','','请再说一遍','tchin zái chuô í biên','pode repetir, por favor?','O mandarim tem tons, então pedir pra repetir é normal e ninguém estranha')
S.append((s4[0],s4[1],s4[2]+ds.nav()))
s5=frase(5,'china_int_p5.jpg','','我在学中文','uô zái chué jôngwén','estou aprendendo chinês','Fala isso no começo da conversa, porque as pessoas costumam falar mais devagar com você',extra=ds.punch('Bora de novo?'))
cta='<div style="position:absolute;left:64px;bottom:56px;z-index:9;width:952px">'+ds.cta('<b>Salva</b> pra treinar antes da viagem',ds.SAVE)+'</div>'
S.append((5,s5[1],'<style>.ds-punch{font-size:84px !important;white-space:nowrap;margin-bottom:10px}</style>'+s5[2]+cta))
for n,bg,body in S:
    k=f'china-sem-visto-{n}'
    open(H+k+'.html','w').write(ds.doc(TH,bg,WASH+body))
    r=subprocess.run(['node',H+'render_a.mjs',H+k+'.html',O+k+'.jpg','1080','1350'],capture_output=True,text=True)
    print(n,r.stdout.strip()[-170:],r.stderr[:100])
