import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Les consequences a retardement : combien de gens la scene emporte vraiment, et que personne d'autre ne disparait.
def folk2():
    out={}
    for p in folk(0):
        if not p[3] and not p[4]: out[p[0]]=out.get(p[0],0)+1
    return out
def scene(m,x,y,name,lost,*state):
    new(); cmd(*state) if state else None; before=None
    go(m,x,y,0); before=folk2()
    new(); cmd(*state) if state else None; cmd(*SET[name]); cmd('days 3'); go(m,x,y,0); after=folk2()
    diff={k:before.get(k,0)-after.get(k,0) for k in set(before)|set(after) if before.get(k,0)!=after.get(k,0)}
    ok=diff==lost; print(('   OK ' if ok else '!!! ')+name,diff,'attendu',lost); ok or FAIL.append(name)
SET={'cabine':('sets boeccabi 2',),'navets':('sets boecnave 2',),'route':('sets boecrout 2',),'eglise choisie':('sets boeckeeg 2',),'providence choisie':('sets boeckepr 2',)}
scene(186,64,118,'cabine',{'Fidèle de la Cabine':6},'sets bocabine_ 3','sets bocabine 3')
scene(182,96,104,'navets',{'Tributaire':2},'sets bonavets 1')
scene(184,96,104,'route',{'Coupe-Route':3},'sets bocolonn 4')
scene(186,64,118,'eglise choisie',{'Fidèle de la Cabine':8},'sets bokermes 4','sets bokercib 3')
scene(177,100,103,'providence choisie',{'Bienheureuse':5,'Bienheureux':4},'sets bokermes 4','sets bokercib 2')
print("ECHECS",FAIL)
