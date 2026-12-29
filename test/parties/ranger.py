# L'armure des Rangers : ce qu'elle vaut, les deux points de Perception et de Chance qui vont et viennent, et chaque arme lourde en main.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
log0=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read(); PID=int(re.search(r'item RANGER (\d+)',log0).group(1)); print('objet',PID)
def flag():
    k=len(log()); cmd('gets borangst',wait=.4); m=re.findall(r'borangst = (-?\d+)',log()[k:]); return int(m[-1]) if m else None
def fiche(n): key('c'); time.sleep(1.5); shot(n); key('Escape'); time.sleep(.8)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); D2=int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*depot2\b',maps).group(1)); SNI=int(re.search(r'item SNIPER (\d+)',log0).group(1))
new(); cmd('stat 1 6','stat 6 5'); go(D2,96,122,0); time.sleep(1); cmd(f'give {PID} 1',f'porte 0 {PID}'); time.sleep(3); check(flag()==1,'le bonus vient avec l armure'); shot('rang_nu')
for pid,nom in ((8,'pistolet'),(10,'fusil'),(SNI,'sniper'),(12,'pulverisateur'),(11,'lanceflamme'),(28,'minigun'),(13,'roquettes'),(115,'supermasse')): cmd(f'give {pid} 1',f'arme 0 {pid}'); time.sleep(1.2); shot('rang_'+nom)
cmd('porte 0 17'); time.sleep(4); check(flag()==0,'et repart avec elle')
DH=int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*dehors\b',maps).group(1)); go(DH,86,94,0); time.sleep(1); cmd(f'tele {h(98,100)} 0')
for w,look in enumerate(('hmboxs','hmboxl')):
    for k,(gun,ammo) in enumerate(((8,30),(10,34),(SNI,34),(354,95),(12,38),(11,32),(28,35),(13,37),(115,0))): cmd(f'cree 49 {92+k*3} {97+w*9-(k%2)} 0 247 {gun} {ammo} 0 {look}',wait=.25)
time.sleep(2); shot('rang_tous'); print('ECHECS',FAIL)
