"""Stories 09 a 13/12/2026 (ids 222 a 235). Uso: build_stories_wk2.py [grupo ...]  grupos: diario_qua bomdia_qui historia_qui sex sab dom"""
import subprocess, sys, json
import numpy as np
from PIL import Image, ImageFilter
import ds
A='/home/rodrigo/.openclaw/workspace/arara_social/'
G=A+'semana_30_06_gen/'; H=A+'semana_23_29_feed/html/'; O=A+'semana_23_29_feed/final/'
LIGHT=dict(ink='#081226',acc='#FFC83D',hl='#FFC83D',under='#B9CCF2')
DARK=dict(ink='#FFFFFF',acc='#FFC83D',hl='#FFC83D',under='#B9CCF2',hltext=1,sub='#EAF1FF')
MINT=dict(ink='#0B2A1E',acc='#FFC83D',hl='#FFC83D',under='#BFE8D4')
def wash(r,g,b,h=980,a0=.9,a1=.62): return f'<div style="position:absolute;left:0;top:0;width:1080px;height:{h}px;background:linear-gradient(180deg,rgba({r},{g},{b},{a0}),rgba({r},{g},{b},{a1}) 62%,rgba({r},{g},{b},0));z-index:1"></div>'
WD=wash(8,16,48); WL=wash(255,247,230,980,.9,.6)
def bgv(src,out,K=0.82):
    """4:5 -> 9:16 com bordas estendidas e borradas"""
    im=Image.open(src).convert('RGB'); w,h=int(1080*K),int(1920*K); im=im.resize((w,h),Image.LANCZOS)
    L=(1080-w)//2; T=1920-h
    a=np.pad(np.array(im),((0,0),(L,1080-w-L),(0,0)),mode='reflect'); a=np.pad(a,((T,0),(0,0),(0,0)),mode='edge')
    base=Image.fromarray(a).filter(ImageFilter.GaussianBlur(24))
    m=np.zeros((1920,1080),np.float32); m[T:,L:L+w]=1
    mk=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(14))
    Image.composite(Image.fromarray(a),base,mk).save(out,quality=95); return out
def full(src,out):
    Image.open(src).convert('RGB').resize((1080,1920),Image.LANCZOS).save(out,quality=95); return out
def crest(p,y0=800,y1=1800):
    a=np.array(Image.open(p).convert('RGB')).astype(int)
    m=(a[...,2]>170)&(a[...,0]<70)&(a[...,1]<140); m[:y0]=False; m[y1:]=False
    ys,xs=np.where(m); y=ys.min(); x=int(np.median(xs[ys<y+8])); return x,y
def render(k,theme,bg,body):
    img=f'<img class="bg" src="file://{bg}">'
    open(H+k+'.html','w').write(ds.doc(theme,None,img+body,story=True))
    r=subprocess.run(['node',H+'render_a.mjs',H+k+'.html',O+k+'.jpg','1080','1920'],capture_output=True,text=True)
    print(k,r.stdout.strip()[-200:],r.stderr[:120])
def fala(main,apoio,idx,hx,cy,mn=560,css=''): return ds.fala(main,apoio,idx=idx,hx=hx,cy=cy,top_min=mn,extra_main_css=css)
def diario(k,theme,w,bg,txt,n):
    render(k,theme,bg,w+ds.zone(ds.label('Diário da Rara'),ds.status(f'{n} de 2'),ds.title(txt,small=True)))
def bomdia(k,theme,w,bg,apoio,main,trad,idx,hx=None,cy=None):
    if hx is None: hx,cy=crest(bg)
    print(k,'crest',hx,cy)
    render(k,theme,bg,w+ds.zone(ds.label('Bom dia da Rara'),ds.title('Bom dia!',small=True),ds.sub(apoio))+fala(main,trad,idx,hx,cy,mn=600))
def historia(k,theme,w,bg,txt,hx,cy,idx):
    render(k,theme,bg,w+ds.zone(ds.label('História do Raro'))+fala(txt,'',idx,hx,cy,mn=420,css='font-size:50px;font-weight:800'))
PIN=lambda s: f'<span style="font-size:.52em;color:#C81E3A;display:block;margin-top:4px">{s}</span>'

def diario_qua():
    b1=full(G+'qua_china_st_p4.jpg',G+'bgs_222.jpg'); b2=full(G+'qua_china_st_p3.jpg',G+'bgs_223.jpg')
    diario('story-222',DARK,WD,b1,'Hoje eu contei no feed que brasileiro pode ir pra China sem visto até 2028, e aí o Raro me ligou lá do interior',1)
    diario('story-223',DARK,WD,b2,'Ele quer saber se dá pra pedir pamonha em mandarim. Eu expliquei que a frase do quanto custa resolve metade do problema, e a outra metade é achar pamonha na China',2)
def bomdia_qui():
    b=full(G+'st_manha_base.jpg',G+'bgs_224.jpg')
    bomdia('story-224',LIGHT,WL,b,'Os turcos desejam isso a quem está trabalhando, e hoje eu desejo pra você',f'Kolay gelsin{PIN("kolái guelsín")}','quer dizer “que o seu trabalho seja leve”',0)
def historia_qui():
    b1=full(G+'st_raro_varanda_base.jpg',G+'bgs_225.jpg'); b2=full(G+'st_raro_p2.jpg',G+'bgs_226.jpg')
    historia('story-225',LIGHT,WL,b1,'Ooooopaaa, bão? A Rara postou hoje umas palavras suecas, e uma delas me deixou encucado, sô. Ombudsman é palavra sueca mesmo?',RARO['hx'],RARO['cy'],0)
    historia('story-226',LIGHT,WL,b2,'É sim. A Suécia criou o cargo em 1809, pra uma pessoa ouvir as reclamações do povo contra o governo. Uai, a palavra viajou o mundo e hoje até jornal brasileiro tem o seu.',RARO['hx'],RARO['cy'],1)
RARO=dict(hx=610,cy=1050)
def sex():
    b=full(G+'st_manha_p2.jpg',G+'bgs_227.jpg')
    bomdia('story-227',LIGHT,WL,b,'É um ditado italiano, e é assim que se aprende idioma, um pouco por dia',f'Piano piano si va lontano{PIN("piáno piáno si va lontáno")}','quer dizer “devagarinho se vai longe”',1)
    # Rara reage (13h): cartao com a capa do Quiz
    f=f'<div style="position:absolute;left:130px;top:760px;width:820px;height:1025px;border-radius:44px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.30);z-index:6;border:10px solid #fff"><img src="file://{O}quiz-italiano-1.jpg" style="width:100%;height:100%;object-fit:cover"></div>'
    bgm='<div style="position:absolute;inset:0;background:linear-gradient(180deg,#DFF3E8 0%,#BFE8D4 55%,#A8DCC3 100%)"></div>'
    render('story-228',MINT,G+'bgs_227.jpg',bgm+ds.zone(ds.label('Rara reage'),ds.title('O Quiz de hoje já está no <span class="hl">feed</span>',small=True),ds.sub('E eu errei a primeira vez, claro. Escolhe a sua letra antes de arrastar'))+f+'<div style="position:absolute;left:64px;top:1830px;z-index:8">'+ds.cta('Arrasta pro post',ds.ARR)+'</div>')
    c=full(G+'st_carente_base.jpg',G+'bgs_229.jpg'); hx,cy=crest(c)
    render('story-229',DARK,c,wash(8,16,48,900)+ds.zone(ds.status('Modo carente'))+fala('Aopaaa, meu delegado! Hoje teve Quiz de italiano, e eu ainda não vi a sua letra nos comentários 👀 Vai ficar com fome de resposta até segunda?','',0,hx,cy,mn=360,css='font-size:52px'))
def sab():
    b=full(G+'st_manha_p3.jpg',G+'bgs_230.jpg')
    bomdia('story-230',LIGHT,WL,b,'Japonês e coreano têm cada um a sua torcida, e essa é a do Japão',f'<span style="font-family:JP,Nunito">がんばって！</span>{PIN("ganbátte")}','quer dizer “força, capricha”',0)
    b1=bgv(G+'sab_sofa_p2.jpg',G+'bgs_231.jpg'); b2=bgv(G+'sab_sofa_p4.jpg',G+'bgs_232.jpg')
    diario('story-231',DARK,WD,b1,'Sábado é dia de dorama aqui no poleiro, e hoje eu postei as palavras coreanas que mais aparecem nas séries',1)
    diario('story-232',DARK,WD,b2,'Só que eu fiquei tão ligada no daebak e no aigo que esqueci de ler a legenda e perdi a história inteira. Amanhã eu volto o episódio, como sempre',2)
def dom():
    b=full(G+'st_manha_p4.jpg',G+'bgs_233.jpg')
    bomdia('story-233',LIGHT,WL,b,'Domingo também conta, e uma frase revisada já é um passo',f'One step at a time{PIN("")}','quer dizer “um passo de cada vez”',1)
    b1=full(G+'st_raro_p3.jpg',G+'bgs_234.jpg'); b2=full(G+'st_raro_p4.jpg',G+'bgs_235.jpg')
    historia('story-234',LIGHT,WL,b1,'Ooooopaaa, bão? Aqui no interior a gente toma chá de tarde, e a Rara me contou que a palavra veio lá da China, sô.',RARO['hx'],RARO['cy'],0)
    historia('story-235',LIGHT,WL,b2,'Os portugueses aprenderam chá com quem falava cantonês, e os ingleses aprenderam tea com outro dialeto chinês. Uai, a mesma folha ganhou dois nomes no caminho.',RARO['hx'],RARO['cy'],1)
if __name__=='__main__':
    for g in (sys.argv[1:] or ['diario_qua','bomdia_qui','historia_qui','sex','sab','dom']): globals()[g]()
