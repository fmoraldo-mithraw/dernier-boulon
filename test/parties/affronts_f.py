# Les trois memes affrontements que affronts.py, mais par la force : la menace, le combat, et ce que le compagnon en dit apres.
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def opts(): return ' | '.join(options()[0].values())
def dit(t): check(pick(t),'reponse : '+t[:50])
def sv(k,v):
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else '?'))
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas',pid); FAIL.append(('compagnon',pid))
def nuit():
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return
        cmd('hours 1',wait=.5)
    check(False,'la nuit')
E,G=16777216+126,16777216+132
def open_w(p,t): pass


def flag(k): n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]); return int(m[-1]) if m else None
def parle(nom,e=0):
    """il nous interpelle tout seul des qu'on approche ; sinon on lui parle"""
    if '[REPLY]' in log()[-1500:] and OPEN[0]: return
    meet(nom,e)
def approche(nom):
    w=next(((q[1],q[2]) for q in folk(0) if nom in q[0] and not q[3] and not q[4]),None); check(w is not None,nom+' est la')
    if not w: return
    n=len(log()); cmd('tele %d 0'%h(w[0]-4,w[1]+3),wait=1)
    for _ in range(12):
        if '[REPLY]' in log()[n:]: break
        time.sleep(.5)
    ok='[REPLY]' in log()[n:]; check(ok,nom+' parle le premier'); OPEN[0]=1 if ok else 0
    if ok: time.sleep(.6); show()
def vivants(*noms): return [q[0] for q in folk(0) if any(z in q[0] for z in noms) and not q[3] and not q[4]]
def wipe(t,e=0):
    for _ in range(6):
        n=len(log()); cmd('who %d'%e,wait=1.5); l=[(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1); cmd('endcombat','heal'); time.sleep(4)
def combat(cle,team,menace,nom):
    dit(menace); shot('aff_%s_1'%nom); pick('Se battre'); OPEN[0]=0; cmd('stat 7 900','heal'); time.sleep(5); shot('aff_%s_2'%nom); wipe(team)
    for _ in range(6):
        n=len(log()); cmd('gets '+cle,wait=.8)
        if ' = 3' in log()[n:]: break
        key('space'); time.sleep(2); cmd('endcombat','heal','hours 1'); time.sleep(3)
    sv(cle,3); cmd('heal')
new(); cmd('sk 14 280','sk 15 300','stat 0 9','stat 4 9','stat 3 9','stat 34 0','give 40 6','give 41 9000','sets bocampba 1','sets bosoif__ 5','sets bofinsoi 4','sets bosignee 0')
print('=== Erdem : on part, on accroche la peau'); go(num('campkh'),103,99,0); time.sleep(1); cmd('endcombat'); meet('Erdem',0); dit('cette chaîne'); dit('Arracher le piquet'); dit('Venez avec moi'); dit('En route'); bye(); time.sleep(2)
cmd('sets boamierd 4','sets boerdhol 3','sets boerdpei 1','days 2',wait=2); mate(E); dit('sèche'); shot('af_peau'); check('dans le coin' not in opts(),'pas encore fini'); dit("où est-ce qu'on l'accroche"); dit('Allons-y'); bye(); sv('boerdacc',1)
cmd('tele %d 0'%h(98,104),wait=1); mate(E); dit('Accrocher la peau'); shot('af_quatre'); dit('Se retourner'); time.sleep(1); OPEN[0]=1; check('jamais existé' in opts(),'Tömör parle le premier'); shot('af_tomor2'); combat('boerdkeb',301,'comme elle est','tomor')
mate(E); dit('Et cette peau'); shot('aff_tomor_3'); dit('dans le coin'); dit('Merci, Erdem'); bye(); sv('boamierd',5)
cmd('entre %d'%num('boulon2')) if False else None
print('=== Gil, au Gue'); go(num('depot2'),96,90,0); time.sleep(1); cmd('sets bogilsig 1','sets bogildem 1'); 
mate(E); dit("J'ai une consigne"); dit('Nos chemins'); dit('Bonne chance'); bye()
meet('Moretti',0); dit('Plus rien ne vous'); bye(); time.sleep(2); cmd('sets boamigil 3','sets bogilreg 4','days 2',wait=2); mate(G); dit('Vous ne dites plus'); shot('af_gil'); dit("pas tout lu"); dit('Et personne ne les'); dit('On ira au Gu'); bye(); sv('bogilken',1)
mate(G); dit('Kenji et fils'); dit('On ira'); bye()
go(num('gue'),62,111,0); time.sleep(2); print('   ',vivants('Kenji')); approche('Hana Kenji'); shot('af_kenji'); combat('bogilkeb',302,'ne touchera à Rose','kenji'); mate(G); dit("C'est réglé"); shot('aff_kenji_3'); dit('signer, maintenant'); dit('beaucoup plus belle'); bye(); sv('boamigil',4)
print('=== Danvers'); cmd('sets bodanver 2','sets bokhalli 1','sets bosarnai 2','sets botemfin 2','sets boboucar 1','sets bocamptu 2'); go(num('depot2'),70,130,0); time.sleep(1); meet('Danvers',0); shot('af_danvers'); dit("Qu'est-ce que vous leur"); dit('Je vous y conduis'); dit('En route'); bye(); sv('bodanver',3)
cmd('sets botemuba 1'); go(num('grotte'),110,90,0); time.sleep(3); check(bool([q for q in folk(0) if 'Danvers' in q[0] and not q[4]]),'il suit dans la grotte'); c=[q for q in folk(0)][:1]
cmd('sets bodannom 1'); time.sleep(3); cmd('inv')
go(num('source'),98,112,0); time.sleep(3); check(bool([q for q in folk(0) if 'Danvers' in q[0] and not q[4]]),'il est a la Source'); meet('Danvers',0); shot('af_source'); dit("J'y vais"); bye(); meet('Sarnaï',0); dit("J'amène quelqu'un"); shot('af_sarnai'); dit('Et la septième'); dit('Se retourner'); time.sleep(1.5); shot('af_enkh0')
if 'Te mettre devant' in opts(): OPEN[0]=1
else: bye(); approche('Enkhtuya')
combat('bodankeb',303,'Te mettre devant','enkht'); meet('Danvers',0); shot('aff_enkht_3'); bye(); meet('Sarnaï',0); shot('aff_enkht_4'); bye()
print('ECHECS',FAIL)
