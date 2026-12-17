# Maakt webformaten en uitsneden voor brand/index.html uit assets/.
from PIL import Image
import glob, os
A='assets/images'; O='brand/img'
for f in glob.glob(A+'/*/*.jpg'):
    im=Image.open(f).convert('RGB'); im.thumbnail((1400,1400))
    im.save(f'{O}/{os.path.basename(f)[:-4]}.webp',quality=82)
crops={ # bestand, (l,t,r,b) als fractie
 'logo-gevel':('zaak/gevel-houten-lamellen.jpg',(.08,.18,.42,.78)),
 'logo-interieur':('zaak/interieur-toog-cactus.jpg',(.55,.3,.95,.55)),
 'logo-stoepbord':('zaak/stoepbord-krijt.jpg',(.25,.1,.75,.36)),
 'logo-beker':('gerechten/bakje-paars.jpg',(.34,.45,.64,.9)),
 'logo-zakje':('gerechten/friet-snacks-doos.jpg',(.36,.3,.68,.48)),
 'logo-wikkel':('gerechten/friet-snacks-doos.jpg',(.16,.0,.48,.24)),
 'bord-krijt':('zaak/stoepbord-krijt.jpg',(.28,.38,.78,.68)),
 'tekening-zak':('sfeer/aardappelzak-muur-sauzen.jpg',(0,0,.62,.55)),
 'papier-biteme':('burgers/burger-spiegelei-plank.jpg',(.68,.1,1,.75)),
 'lichtbak':('gerechten/soep-goodvibes.jpg',(0,0,1,.5)),
}
for n,(f,b) in crops.items():
    im=Image.open(f'{A}/{f}').convert('RGB'); w,h=im.size
    c=im.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h))); c.thumbnail((1000,1000))
    c.save(f'{O}/{n}.webp',quality=85)
im=Image.open('assets/logo/de-ketel-logo-512.jpg').convert('RGB'); im.save(f'{O}/logo-512.webp',quality=90)
