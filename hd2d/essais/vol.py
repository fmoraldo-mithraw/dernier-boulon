# vol.py nom... : les lasers puis les plasmas en vol
import sys,os
from PIL import Image,ImageDraw
n=sys.argv[1:]; o=Image.new('RGB',(1800,len(n)*4*300))
for r,a in enumerate(n):
    for p in range(2):
        for k in range(8):
            f=f'E:/hd2d-essai/vues/{a}_{700+p*10+k}.bmp'
            if os.path.exists(f): i=Image.open(f).convert('RGB').crop((500,80,2060,1120)).resize((450,300)); ImageDraw.Draw(i).text((3,2),f'{a} {700+p*10+k}',fill=(0,255,0)); o.paste(i,(450*(k%4),300*(4*r+2*p+k//4)))
o.save('E:/hd2d-essai/vues/zoom.png')
