"""Cola a Rara canonica (C01) na cena vazia, na escala exata. Uso: pasta.py cena.jpg saida.jpg altura_px feet_x feet_y [corte_cauda_y]"""
import sys, numpy as np
from PIL import Image, ImageFilter
cena,saida,alt,fx,fy=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
R=Image.open('/home/rodrigo/.openclaw/workspace/arara_social/voar_em_bando/ref/C01.png').convert('RGB')
a=np.array(R).astype(int)
bg=(abs(a[...,0]-a[...,1])<14)&(abs(a[...,1]-a[...,2])<14)&(a[...,0]>100)&(a[...,0]<160)
m=~bg
m[835:]=False  # corta a cauda reta
ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
rgb=R.crop((x0,y0,x1+1,y1+1)); mk=Image.fromarray((m[y0:y1+1,x0:x1+1]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))
s=alt/rgb.size[1]; sz=(int(rgb.size[0]*s),alt)
rgb=rgb.resize(sz,Image.LANCZOS); mk=mk.resize(sz,Image.LANCZOS)
C=Image.open(cena).convert('RGB'); C.paste(rgb,(fx-sz[0]//2,fy-sz[1]),mk); C.save(saida,quality=95); print(sz)
