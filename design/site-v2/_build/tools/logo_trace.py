import numpy as np, vtracer, re
from PIL import Image, ImageFilter
src=Image.open('/Users/jasperimpens/WIZARTS/frituur-ketel/assets/logo/de-ketel-logo-512.jpg').convert('L')
S=4
im=src.resize((512*S,512*S),Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.5))
a=np.array(im).astype(float)
yy,xx=np.mgrid[0:512*S,0:512*S]/S
r=np.hypot(xx-256,yy-262)
def trace(mask,name,thr=175):
    b=(a<thr)&mask
    Image.fromarray(((~b)*255).astype('uint8')).save(name+'.png')
    c=vtracer.Config.bw(); c.filter_speckle=40; c.corner_threshold=60; c.path_precision=1; c.mode='spline'
    svg=c.convert_bytes(open(name+'.png','rb').read(),'png')
    paths=re.findall(r'<path[^>]*/>',svg)
    return paths
word=trace((r<214)&(yy>140)&(yy<380)&(xx>62)&~((xx<88)&(yy<188)),'word')
ring=trace(((r>=214)|(xx<=62))&(r<252),'ring')
print(len(word),len(ring))
import json; json.dump({'word':word,'ring':ring},open('paths.json','w'))
