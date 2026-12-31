import sys,glob
from PIL import Image,ImageChops,ImageStat
n=sys.argv[1]; F=sorted(glob.glob(f'E:/hd2d-essai/vues/{n}_*.png'),key=lambda f:int(f.split('_')[-1][:-4])); v=[Image.open(f).convert('RGB').crop((0,0,1280,620)) for f in F]
d=[ImageChops.difference(v[k],v[k+1]) for k in range(len(v)-1)]
m=[round(sum(ImageStat.Stat(x).mean)/3,2) for x in d]; print(n,m)
k=max(range(len(m)),key=lambda i:m[i]); o=Image.new('RGB',(1280,930)); o.paste(v[k].resize((640,310)),(0,0)); o.paste(v[k+1].resize((640,310)),(640,0)); o.paste(d[k].point(lambda x:min(255,x*3)),(0,310)); o.save('E:/hd2d-essai/vues/zoom.png')
