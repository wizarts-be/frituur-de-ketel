import numpy as np, sys
from PIL import Image, ImageFilter
from scipy import ndimage as nd
src=sys.argv[1]; out=sys.argv[2]
im=Image.open(src).convert('RGB')
W=int(sys.argv[3]) if len(sys.argv)>3 else im.width
im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
hsv=np.array(im.convert('HSV')).astype(float)
h,s,v=hsv[...,0]*360/255,hsv[...,1]/255,hsv[...,2]/255
bg=(h>38)&(h<68)&(s>0.55)
bg=nd.binary_opening(bg,iterations=2)
fg=~bg
lab,n=nd.label(fg)
sizes=nd.sum(fg,lab,range(1,n+1))
keep=np.zeros_like(fg)
for i,sz in enumerate(sizes,1):
    if sz>fg.size*0.002: keep|=(lab==i)
keep=nd.binary_fill_holes(keep)
keep=nd.binary_closing(keep,iterations=3)
keep=nd.binary_fill_holes(keep)
keep=nd.binary_erosion(keep,iterations=2)
a=Image.fromarray((keep*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
rgba=im.copy(); rgba.putalpha(a)
rgba.save(out)
prev=Image.new('RGB',im.size,(20,20,20)); prev.paste(rgba,(0,0),rgba); prev.thumbnail((900,900)); prev.save(out+'.prev.jpg')
