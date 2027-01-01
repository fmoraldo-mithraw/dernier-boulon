# film.py nom x0 y0 x1 y1 [colonnes] : les photos brutes d'une suite, decoupees et numerotees
import sys,glob,re
from PIL import Image,ImageDraw
n=sys.argv[1]; b=tuple(map(int,sys.argv[2:6])); c=int(sys.argv[6]) if len(sys.argv)>6 else 6
F=sorted(glob.glob(f'E:/hd2d-essai/vues/{n}_*.bmp'),key=lambda f:int(re.findall(r'_(\d+)\.',f)[-1])); F=[f for f in F if not f.endswith('_999.bmp')]
w=1800//c; h=w*(b[3]-b[1])//(b[2]-b[0]); o=Image.new('RGB',(w*c,h*((len(F)+c-1)//c)))
for k,f in enumerate(F):
    i=Image.open(f).convert('RGB').crop(b).resize((w,h)); ImageDraw.Draw(i).text((4,2),re.findall(r'_(\d+)\.',f)[-1],fill=(0,255,0)); o.paste(i,(w*(k%c),h*(k//c)))
o.save('E:/hd2d-essai/vues/zoom.png'); print(len(F),o.size)
