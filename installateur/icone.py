"""L'icone de l'installateur : une tete de boulon jaune, un 47 dessus. python3 icone.py boulon.ico"""
import math,sys
from PIL import Image,ImageDraw,ImageFont
S=1024; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im); c=S/2
def hexa(r,t=0): return [(c+r*math.cos(math.radians(60*k+t)),c+r*math.sin(math.radians(60*k+t))) for k in range(6)]
d.polygon(hexa(500),fill=(22,44,92,255)); d.polygon(hexa(440),fill=(246,206,64,255)); d.ellipse((c-300,c-300,c+300,c+300),fill=(22,44,92,255)); d.ellipse((c-262,c-262,c+262,c+262),fill=(238,190,40,255))
f=next(x for x in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/mnt/c/Windows/Fonts/arialbd.ttf') if __import__('os').path.exists(x)); f=ImageFont.truetype(f,330); b=d.textbbox((0,0),'47',font=f); d.text((c-(b[0]+b[2])/2,c-(b[1]+b[3])/2),'47',font=f,fill=(22,44,92,255))
im.save(sys.argv[1],sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
