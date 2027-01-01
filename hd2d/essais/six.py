# six.py nom... : les six directions d'un tir, une ligne par essai
import sys,os
from PIL import Image,ImageDraw
n=sys.argv[1:]; X=int(os.environ.get('X',1280)); Y=int(os.environ.get('Y',640)); o=Image.new('RGB',(1800,300*len(n)))
for r,a in enumerate(n):
    for d in range(6):
        f=f'E:/hd2d-essai/vues/{a}_{300+d}.bmp'
        if os.path.exists(f): i=Image.open(f).convert('RGB').crop((X-150,Y-150,X+150,Y+150)); ImageDraw.Draw(i).text((3,2),f'{a} d{d}',fill=(0,255,0)); o.paste(i,(300*d,300*r))
o.save('E:/hd2d-essai/vues/zoom.png')
