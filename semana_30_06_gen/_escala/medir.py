"""Mede a ave no recorte: medir.py arquivo -> altura % do recorte (alvo ~25)"""
import sys, numpy as np
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); W,H=im.size; a=np.array(im).astype(int)
m=(a[...,2]>160)&(a[...,0]<80)&(a[...,1]<150); m[:int(H*.4)]=False
ys,xs=np.where(m)
y=(a[...,0]>210)&(a[...,1]>160)&(a[...,2]<90); y[:int(H*.4)]=False
yy,xx=np.where(y)
print(sys.argv[1],'altura %',round((yy.max()-ys.min())/H*100,1),'pes y',round(yy.max()/H,3))
