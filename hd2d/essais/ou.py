import re,bisect
L=[];G=[]
for l in open('E:/hd2d-essai/sortie/ddraw.map',encoding='latin1'):
    m=re.match(r'\s*\d{4}:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8})\s',l)
    if m: L.append((int(m[2],16),m[1]))
    m=re.search(r'Preferred load address is ([0-9a-f]+)',l)
    if m: base=int(m[1],16)
for l in open('E:/hd2d-essai/sfall/sfall/FalloutEngine/FunctionOffsets_def.h'):
    m=re.match(r'FUNC\((\w+),\s*(0x\w+)\)',l)
    if m: G.append((int(m[2],16),m[1]))
L.sort(); G.sort(); t=open('E:/hd2d-essai/essai_jeu/plantage.txt').read(); real=int(re.search(r'base (\w+)',t)[1],16)
def nom(v):
    if 0x410000<v<0x4FE000: K,a,w=G,v,'jeu'
    else: K,a,w=L,v-real+base,'sfall'
    i=bisect.bisect_right(K,(a,'~'))-1
    return f'{w} {K[i][1]}+{a-K[i][0]:x}' if i>=0 and a-K[i][0]<0x9000 else f'? {v:x}'
print(t.splitlines()[0]); print('->',nom(int(re.search(r'eip (\w+)',t)[1],16)))
for v in re.findall(r'pile (\w+)',t): print('  ',v,nom(int(v,16)))
