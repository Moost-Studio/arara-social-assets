import subprocess, json
from PIL import Image
import ds
G='/home/rodrigo/.openclaw/workspace/arara_social/semana_30_06_gen/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
TH=dict(ink='#2A1250',acc='#7B3FE4',hl='#FFD25E',under='#CDBBF0',ctaacc='#6A2FD0')
WASH='<div style="position:absolute;left:0;top:0;width:1080px;height:620px;background:linear-gradient(180deg,rgba(240,234,252,.92),rgba(240,234,252,.7) 60%,rgba(240,234,252,0))"></div>'
EXTRA='''.ds-nav{background:#FFD25E}
.eq{display:inline-flex;background:#2A1250;color:#FFD25E;border-radius:40px;padding:14px 34px;font-weight:900;font-size:40px;letter-spacing:.04em;margin-top:22px;white-space:nowrap}
.ds-cta .ic svg{stroke:#fff}
.big{font-weight:900;font-size:88px;line-height:1;letter-spacing:.01em;margin-bottom:16px;color:#2A1250}
'''
def prep(n,src):
    im=Image.open(G+src).convert('RGB').resize((1080,1350),Image.LANCZOS); c=Image.new('RGB',(1080,1350)); c.paste(im,(0,28)); c.paste(im.crop((0,0,1080,28)).transpose(Image.FLIP_TOP_BOTTOM),(0,0)); p=G+f'bg_sex_{n}.jpg'; c.save(p,quality=93); return p
LB=ds.label('Falso amigo')
def par(n,src,palavra,texto,eq):
    return (n,prep(n,src),ds.zone(LB,ds.badge('Espanhol'),f'<div class="big" data-box="title">{palavra}</div>',ds.card(texto),f'<div class="eq">{eq}</div>')+ds.nav())
S=[(1,prep(1,'sex_base.jpg'),ds.zone(LB,ds.title('Espanhol do trabalho tem <span class="hl">pegadinha</span>'),ds.sub('Essas 4 palavras parecem português, mas no escritório querem dizer outra coisa'))+ds.nav()),
par(2,'sex_v2.jpg','OFICINA','Em espanhol, oficina é o escritório. Se o carro quebrar, aí você procura um taller.','OFICINA = ESCRITÓRIO'),
par(3,'sex_v3.jpg','CONTESTAR','Quando o chefe pede pra contestar el correo, ele só quer que você responda o e-mail, e não que discorde dele.','CONTESTAR = RESPONDER'),
par(4,'sex_v4.jpg','APELLIDO','No formulário, apellido é o sobrenome. O apelido que os amigos te dão, em espanhol, é apodo.','APELLIDO = SOBRENOME'),
par(5,'sex_v5.jpg','BORRAR','Borrar el archivo é apagar o arquivo, por isso pensa duas vezes antes de clicar.','BORRAR = APAGAR'),
(6,prep(6,'sex_v6.jpg'),'<style>.ds-punch{color:#6A2FD0 !important;font-size:84px !important;white-space:nowrap}</style>'+ds.zone(LB,ds.punch('Bora de novo?'),ds.sub('Errou alguma? Revisa as quatro com calma, porque elas aparecem toda semana no trabalho'),ds.cta('<b>Manda</b> pro amigo que trabalha com espanhol',ds.SEND)))]
for n,bg,body in S:
    k=f'falso-amigo-1-{n}'
    open(H+k+'.html','w').write(ds.doc(TH,bg,WASH+body,extra_css=EXTRA))
    r=subprocess.run(['node',H+'render_a.mjs',H+k+'.html',O+k+'.jpg','1080','1350'],capture_output=True,text=True)
    print(n,r.stdout.strip()[-170:],r.stderr[:100])
