import glob,sys
from PIL import Image
f=sorted(glob.glob(f'E:/hd2d-essai/vues/{sys.argv[1]}_*.png'),key=lambda n:int(n.split('_')[-1][:-4]))[:12]
o=Image.new('RGB',(1280,311*((len(f)+1)//2)))
for k,n in enumerate(f): o.paste(Image.open(n).crop((0,0,1280,620)).resize((640,310)),(640*(k%2),311*(k//2)))
o.save(f'E:/hd2d-essai/vues/{sys.argv[1]}-planche.png'); print([x.split('_')[-1] for x in f])
