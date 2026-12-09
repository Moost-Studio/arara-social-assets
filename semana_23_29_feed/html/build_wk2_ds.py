"""Semana 09 a 13/12/2026: Nobel (qui), Quiz italiano (sex), Girias coreanas (sab), Revisao de domingo (dom).
Uso: build_wk2_ds.py [nobel|quiz|coreano|domingo ...]  (sem argumento, roda todos)"""
import subprocess, sys
from PIL import Image
import ds
G='/home/rodrigo/.openclaw/workspace/arara_social/semana_30_06_gen/'
H='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/html/'
O='/home/rodrigo/.openclaw/workspace/arara_social/semana_23_29_feed/final/'
def grad(r,g,b,h,a0=.95,a1=.82): return f'<div style="position:absolute;left:0;top:0;width:1080px;height:{h}px;background:linear-gradient(180deg,rgba({r},{g},{b},{a0}),rgba({r},{g},{b},{a1}) 62%,rgba({r},{g},{b},0));z-index:1"></div>'
TH={'L':dict(ink='#0B1B3A',acc='#FFC83D',hl='#FFC83D',under='#DCEBFF',ctaacc='#2457E6'),
    'M':dict(ink='#0B2A1E',acc='#FFC83D',hl='#FFC83D',under='#BFE8D4',ctaacc='#0E8A5A'),
    'D':dict(ink='#FFFFFF',acc='#FFC83D',hl='#FFC83D',under='#BFD0FF',hltext=1,sub='#EAF1FF',ctaacc='#FFC83D')}
WASH={'L':lambda h=660: grad(238,245,253,h),'M':lambda h=700: grad(226,246,236,h),'D':lambda h=700: grad(8,16,48,h,.9,.7)}
PUNCH={'L':'#2457E6','M':'#0E8A5A','D':'#FFC83D'}
FKR=ds.F+'NotoSansKR.ttf'
EXTRA=("@font-face{font-family:'KR';src:url('file://"+FKR+"');font-weight:100 900}"
 ".big{font-weight:900;font-size:88px;line-height:1;letter-spacing:.01em;margin-bottom:6px;color:var(--ink)}"
 ".pron{font-weight:800;font-size:34px;line-height:1.1;color:var(--ctaacc);margin-bottom:18px}"
 ".botbox{position:absolute;left:64px;bottom:56px;width:952px;z-index:8}"
 ".qb{display:flex;align-items:center;gap:20px;background:#fff;border-radius:44px;height:84px;padding:0 34px 0 14px;font-weight:900;font-size:42px;color:#081226;border-bottom:8px solid rgba(8,18,38,.16);box-shadow:0 12px 22px rgba(8,18,38,.14);margin-bottom:14px;width:780px;white-space:nowrap}"
 ".qb .l{flex:none;width:56px;height:56px;border-radius:50%;background:#081226;color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px}"
 ".qb.ok{background:#22B573;color:#fff;border-bottom-color:#16804F}.qb.ok .l{background:#fff;color:#16804F}.qb.off{opacity:.5}"
 ".grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;width:952px;margin-bottom:10px}"
 ".grid .ds-card{padding:20px 28px 22px}.grid .ct{font-size:38px!important}")
def prep(tag,n,src,frac=0.34):
    p=G+f'bg_{tag}_{n}.jpg'
    if src.startswith('_escala/'):  # cena em escala medida: corte apertado, ave a ~34% da altura
        subprocess.run(['python3',G+'_escala/corte.py',G+src,p,'1080','1350',str(frac),'0.07'],check=True,capture_output=True)
        return p
    im=Image.open(G+src).convert('RGB').resize((1080,1350),Image.LANCZOS); im.save(p,quality=93); return p
def big(t,fam=''): return f'<div class="big" data-box="title" style="font-family:{fam}">{t}</div>' if fam else f'<div class="big" data-box="title">{t}</div>'
def pron(t): return f'<div class="pron">{t}</div>'
def bot(h): return f'<div class="botbox" data-box="card">{h}</div>'
def punch_css(k): return f'<style>.ds-punch{{color:{PUNCH[k]} !important;font-size:84px !important;white-space:nowrap}}</style>'
def render(tag,slides):
    for n,(th,bg,body,wh) in enumerate(slides,1):
        k=f'{tag}-{n}'
        open(H+k+'.html','w').write(ds.doc(TH[th],bg,WASH[th](wh)+body,extra_css=EXTRA))
        r=subprocess.run(['node',H+'render_a.mjs',H+k+'.html',O+k+'.jpg','1080','1350'],capture_output=True,text=True)
        print(k,r.stdout.strip()[-150:],r.stderr[:100])

def nobel():
    LB=ds.label('Palavras do mundo'); b=lambda n,s: prep('nobel',n,s)
    def card(n,src,word,p,txt): return ('L',b(n,src),ds.zone(LB,ds.badge('Sueco'),big(word),pron(p),ds.card(txt))+ds.nav(),660)
    S=[('L',b(1,'_escala/cafe_recorte_int.jpg'),ds.zone(LB,ds.title('Hoje o mundo olha pra <span class="hl">Estocolmo</span>'),ds.sub('Todo 10 de dezembro a maioria dos prêmios Nobel é entregue lá, então eu aproveitei pra aprender 4 palavras suecas'))+ds.nav(),660),
     card(2,'_escala/cafe_int_p2b.jpg','FIKA','fíka','É a pausa pro café com um docinho, quase sempre acompanhada de conversa. Na Suécia, ela é sagrada no trabalho'),
     card(3,'_escala/cafe_int_p3.jpg','LAGOM','lágom','Quer dizer na medida certa, nem muito nem pouco. É o jeito sueco de viver sem exagero'),
     card(4,'_escala/cafe_int_p4.jpg','SMÖRGÅSBORD','smér-gos-bórd','É uma mesa farta de pratos frios e quentes, e em inglês a palavra virou sinônimo de muita variedade'),
     card(5,'_escala/cafe_recorte_int.jpg','OMBUDSMAN','ómbuds-man','Essa você já conhece, porque ela veio do sueco e chegou até o português. Lá ela quer dizer representante'),
     ('L',b(6,'_escala/cafe_int_p2b.jpg'),punch_css('L')+ds.zone(LB,ds.punch('Bora de novo?'),ds.sub('Repete as quatro em voz alta, porque o sueco tem uma melodia própria'),ds.cta('<b>Manda</b> pro amigo que vive fazendo fika no trabalho',ds.SEND)),660)]
    render('nobel-palavras',S)

def quiz():
    LB=ds.label('Quiz da Rara'); b=lambda n,s: prep('quiz',n,s)
    def opts(ok=None):
        o=[('A','Sono fame'),('B','Ho fame'),('C','Sto fame')]
        return ''.join(f'<div class="qb {"" if ok is None else ("ok" if l==ok else "off")}"><span class="l">{l}</span>{t}</div>' for l,t in o)
    c=lambda t,s='',extra='': ds.card(t,s,extra)
    g3='<div class="grid">'+c('Ho sete','estou com sede')+c('Ho freddo','estou com frio')+c('Ho caldo','estou com calor')+c('Ho sonno','estou com sono')+'</div>'
    g4='<div class="grid">'+c("J'ai faim",'',ds.badge('Francês'))+c('Tengo hambre','',ds.badge('Espanhol'))+'<div style="grid-column:1 / span 2">'+c('Ich habe Hunger','',ds.badge('Alemão'))+'</div></div>'
    S=[('M',b(1,'sex_trattoria_base_v2.jpg'),ds.zone(LB,ds.title('Como se diz <span class="hl">estou com fome</span> em italiano?'),opts(),ds.sub('Escolhe uma letra e comenta antes de arrastar'))+ds.nav(),720),
     ('M',b(2,'sex_trat_p2.jpg'),ds.zone(LB,ds.title('A certa é a <span class="hl">B</span>, Ho fame'),opts('B'),ds.sub('Em italiano você não está com fome, você tem fome'))+ds.nav(),720),
     ('M',b(3,'sex_trat_p3.jpg'),ds.zone(LB,ds.title('O mesmo vale pra sede, frio, calor e sono',small=True),g3)+ds.nav(),700),
     ('M',b(4,'sex_trattoria_base_v2.jpg'),ds.zone(LB,ds.title('O francês, o espanhol e o alemão também têm <span class="hl">fome</span>',small=True),g4)+ds.nav(),700),
     ('M',b(5,'sex_trat_p4.jpg'),ds.zone(LB,ds.title('Já o inglês faz do <span class="hl">jeito dele</span>'),ds.card("I'm hungry",'eu estou faminto'),'<div class="gap" style="--g:18px"></div>'+ds.sub('Por isso quem fala inglês costuma errar o italiano'))+ds.nav(),700),
     ('M',b(6,'sex_trat_p2.jpg'),punch_css('M')+ds.zone(LB,ds.punch('Bora de novo?'),ds.sub('Errou a letra? Faz parte, porque o português engana mesmo'),ds.cta('<b>Comenta</b> a letra que você escolheu',ds.MSG)),600)]
    render('quiz-italiano',S)

def coreano():
    LB=ds.label('Gírias'); b=lambda n,s: prep('kr',n,s)
    def card(n,src,word,p,txt): return ('D',b(n,src),ds.zone(LB,ds.badge('Coreano'),big(word,"KR,Nunito"),pron(p))+bot(ds.card(txt))+ds.nav(),380)
    S=[('D',b(1,'sab_sofa_base.jpg'),ds.zone(LB,ds.title('4 palavras do <span class="hl">coreano</span> que todo fã de dorama já ouviu'))+ds.caption('Você vai reconhecer o som na hora, e agora vai saber o que quer dizer')+ds.nav(),380),
     card(2,'sab_sofa_p2.jpg','대박','tébak','É o nosso “que demais”, pra quando alguma coisa surpreende ou dá muito certo'),
     card(3,'sab_sofa_p3.jpg','진짜?','djindja','Quer dizer “sério?” ou “de verdade”, e aparece em toda cena de fofoca'),
     card(4,'sab_sofa_p4.jpg','아이고','aigô','É o suspiro de “ai, ai, ai”, pra cansaço, susto ou pena. Os avós dos doramas falam isso o tempo todo'),
     card(5,'sab_sofa_p5.jpg','화이팅!','hwaiting','Vem do inglês “fighting” e quer dizer “força, vai lá”. É a torcida que um amigo faz pro outro'),
     ('D',b(6,'sab_sofa_base.jpg'),punch_css('D')+ds.zone(LB,ds.punch('Bora de novo?'),ds.sub('Repete as quatro em voz alta no próximo episódio, porque assim elas grudam'))+'<div class="ds-scrim"></div>'+bot(ds.cta('<b>Manda</b> pro amigo que maratona dorama',ds.SEND)),420)]
    render('girias-coreano',S)

def domingo():
    LB=ds.label('Revisão de domingo'); b=lambda n,s: prep('dom',n,s)
    def fr(th,n,src,badge,word,p,txt,fam='',h=660):
        items=[LB,ds.badge(badge),big(word,fam)]+([pron(p)] if p else [])+[ds.card(txt)]
        return (th,b(n,src),ds.zone(*items)+ds.nav(),h)
    kr=fr('D',5,'sab_sofa_p5.jpg','Coreano','화이팅!','hwaiting','força, vai lá',"KR,Nunito",380)
    kr=('D',kr[1],ds.zone(LB,ds.badge('Coreano'),big('화이팅!',"KR,Nunito"),pron('hwaiting'))+bot(ds.card('força, vai lá'))+ds.nav(),380)
    S=[('D',b(1,'qua_china_p5.jpg'),ds.zone(LB,ds.title('A semana teve 4 idiomas, e eu separei <span class="hl">uma frase</span> de cada dia'),ds.sub('Revisar no domingo é o que faz a frase voltar na hora certa'))+ds.nav(),500),
     fr('D',2,'qua_china_p4.jpg','Mandarim','请再说一遍','tchin zái chuô í biên','pode repetir, por favor?',"NSC,Nunito",600),
     fr('L',3,'qui_cafe_p2.jpg','Sueco','Fika','','a pausa pro café com conversa'),
     fr('M',4,'sex_trat_p2.jpg','Italiano','Ho fame','','estou com fome',h=700),
     kr,
     ('L',b(6,'qui_cafe_p6.jpg'),ds.zone(LB,ds.title('No app, as frases que você erra voltam pra revisar no <span class="hl">momento certo</span>',small=True),ds.sub('Assim o jeito certo fica na memória'),ds.cta('<b>Salva</b> pra revisar a semana toda',ds.SAVE)),660)]
    render('revisao-domingo',S)

if __name__=='__main__':
    run=sys.argv[1:] or ['nobel','quiz','coreano','domingo']
    for r in run: globals()[r]()
