"""Corte apertado centrado na ave, mantendo a escala. Uso: corte.py src out W H frac_altura [margem_pes=0.08]
frac_altura = altura da ave / altura do corte (ex.: 0.34). Mede a ave por cor (topete azul ao amarelo dos pes)."""
import sys, numpy as np
from PIL import Image
src,out,W,H,frac=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
marg=float(sys.argv[6]) if len(sys.argv)>6 else 0.08
im=Image.open(src).convert('RGB'); w,h=im.size; a=np.array(im).astype(int)
m=(a[...,2]>160)&(a[...,0]<80)&(a[...,1]<150); m[:int(h*.35)]=False
ys,xs=np.where(m); top=ys.min()
y=(a[...,0]>210)&(a[...,1]>160)&(a[...,2]<90); y[:int(h*.35)]=False
yy,xx=np.where(y); feet=yy.max()
bird=feet-top; cx=int((xs.min()+xs.max())/2)
ch=int(bird/frac); cw=int(ch*W/H)
if cw>w: cw=w; ch=int(cw*H/W)
y1=int(feet+marg*ch); y0=y1-ch
if y1>h: y1=h; y0=y1-ch
if y0<0: y0=0; y1=ch
x0=min(max(cx-cw//2,0),w-cw)
im.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS).save(out,quality=94)
print('ave',bird,'px; corte',cw,ch,'; frac real',round(bird/ch,3),'; feet em',round((feet-y0)/ch,3))
