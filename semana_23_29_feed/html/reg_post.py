"""Uso: reg_post.py <post-id> <prefixo-final> <n-slides> <cabecalho-do-plano, ex. '## QUI 03'> [arquivo-do-plano]
Copia final/<prefixo>-N.jpg para img/posts/<post-id>-N.jpg, registra em posts.json com a legenda do plano."""
import json, shutil, sys, os
B='/home/rodrigo/.openclaw/workspace/arara_social/'
pid,pref,n,head=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
PLANO=sys.argv[5] if len(sys.argv)>5 else 'semana_30_06_plano.md'
t=open(B+PLANO).read()
i=t.index(head); j=t.index('Legenda\n',i)+8; k=t.index('\n\nStories',j)
cap=t[j:k].strip()
for s in range(1,n+1):
    shutil.copyfile(f'{B}semana_23_29_feed/final/{pref}-{s}.jpg',f'{B}img/posts/{pid}-{s}.jpg')
d=json.load(open(B+'posts.json'))
d[pid]={"images":[f"posts/{pid}-{s}.jpg" for s in range(1,n+1)],"caption":cap}
json.dump(d,open(B+'posts.json','w'),ensure_ascii=False,indent=1)
print('ok',pid,len(cap),'chars na legenda')
