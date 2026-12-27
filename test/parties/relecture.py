import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Les repliques corrigees par la relecture des enchainements : elles apparaissent bien, et au bon moment.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def said(w,n): return w in log()[n:]
def who(w,e=0): return [p for p in folk(e) if w in p[0]]
def alive(w,e=0): return [p for p in who(w,e) if not p[3]]
S=33554432
new(); cmd('stat 6 10','give 41 3000')
print('=== Moise, apres les combinaisons'); cmd('sets botombe_ 3'); go(175,88,108,0); meet('Moïse',0); bye(); n=len(log()); meet('Moïse',0); pick("Qu'est-ce qui s'est passé"); show(); shot('r1'); pick('enterr'); shot('r1b'); check(pick('Baisser la t'),'il ne sert plus de cafe'); show(); check('sorti qu\'une tasse' in log()[n:],'phrase de milieu'); shot('r2'); bye()
print('=== Gontran, premiere fois'); go(182,96,104,0); meet('Gontran',0); check(pick('cet endroit'),'il demande'); check(pick('passer ton épreuve'),'et on peut lui demander l epreuve'); shot('r3'); bye()
print('=== Achille et le bouton'); cmd('sets bosubout 1','sets bomaire_ 1'); go(176,93,100,0); meet('Achille',0); shot('r4'); o=options()[0]; check(any('Lui couper un bouton' in x for x in o.values()),'le bouton se vole avant d en parler'); bye()
print('=== des affaires pour une morte'); cmd('sets boarticl 4','sets bosept__ 2','setg 685 16'); go(177,62,106,0); gv(96,7); gv(374,5)
print('=== Odilon vit, Vasseur est morte'); cmd('sets boarticl 1'); go(174,100,100,1); gv(96,1); meet('Odilon',1); shot('r5'); check(pick('Vasseur voulait votre mort'),'on lui dit que c est fini'); shot('r6'); bye(); gv(96,5)
print("ECHECS",FAIL)
