import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Blandine de Church-City : elle ne suit qu'au-dessus de 120 % en Medecine ou en Science. Les deux autres compagnons : Sidonie (trois signatures, l'accord de la capitaine, la paie, la greve) et Classeur 9 (la panne, la releve, le rangement).
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):      # un compagnon bouge : on lui parle par son prototype
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas'); FAIL.append(('compagnon',pid))
def said(w,n): return w in log()[n:]
def opts(): return ' | '.join(options()[0].values())
def tries(text,ok,var=None,n=8):      # un jet : on recommence le lendemain
    for _ in range(n):
        if not pick(text): return False
        t=opts(); 
        if any(o in t for o in ok): return True
        bye(); cmd('days 1',wait=1.5); return None
new(); cmd('stat 6 10','stat 4 10','give 41 3000')
print('=== trop peu savant'); go(186,112,92,0); shot('b0a'); meet('Blandine',0); shot('b1a'); check("L'examiner" not in opts(),'pas d examen possible'); check(pick('Vous pouvez me suivre'),'l epreuve'); shot('b2a'); check('je les aurai lus' in opts(),'elle dit non'); bye(); gv(372,1)
print('=== assez savant'); cmd('sk 7 130'); meet('Blandine',0); shot('b3a'); check(pick("L'examiner"),'l examen'); shot('b4a'); check(pick('deux'),'le coeur'); shot('b5a'); check(pick('souvent nécessaire'),'elle vient'); shot('b6a'); pick('Alors, courez'); bye(); gv(372,2)
print('=== elle soigne'); cmd('stat 7 200'); n=len(log()); cmd('days 1',wait=3); shot('b7a'); go(174,64,100,2); shot('b8a'); check(any('Blandine' in p[0] for p in folk(2)),'elle suit dans l abri'); mate(131); check(pick('cet endroit'),'le lieu'); shot('b9a'); bye()
cmd('sets boblasoi 3'); mate(131); check(pick('Je ne suis pas le Docteur'),'la verite'); shot('b10a'); bye(); gv(372,3)
print("ECHECS",FAIL)
