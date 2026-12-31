# Les quatre memes voyages que voyages.py, mais le combat tout de suite, a la premiere rencontre : les bandes doivent attaquer d'elles-memes. voyages_f:iris n'en joue qu'un.
import os
S0=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'voyages.py'),encoding='utf-8').read(); exec(S0[:S0.index("if joue('iris'):")])
QUI=os.environ.get('NOM','voyages_f').split('_')[-1]
def joue(n): return QUI in ('f',n)
def vite(cle,team,nom,menace,lieu,point,dx=-5,dy=-4):
    go(lieu,*point,0); time.sleep(2); approche(nom,dx,dy); dit(menace); pick('Se battre'); OPEN[0]=0; cmd('stat 7 900','heal'); n=len(log()); t=time.time()
    while time.time()-t<12 and 'combat' not in log()[n:].lower(): time.sleep(.5)
    time.sleep(4); shot('vf_%s'%cle[2:6]); n=len(log()); cmd('incombat',wait=.8); print('   ',log()[n:].strip()[:120]); wipe(team); time.sleep(2)
    for _ in range(5):
        n=len(log()); cmd('gets '+cle,wait=.8)
        if ' = 3' in log()[n:]: break
        key('space'); time.sleep(2); cmd('endcombat','heal','hours 1'); time.sleep(3)
    sv(cle,3)
if joue('iris'):
    new(); cmd(*base,'setg 680 3','setg 684 2','setg 685 1','setg 688 2','sets bovuaugu 1'); go(174,64,100,2); meet('Iris',2); pick('êtes morte'); pick("tombée dans l'escalier"); dit("C'est bien pour ça que personne"); bye(); cmd('sets boamiris 5','sets boirivox 1'); vite('bobasset',304,'Basset','repart avec elle',177,(60,103))
if joue('sidonie'):
    new(); cmd(*base,'sets bosidoni 3','sets bosiddit 1'); go(178,92,108,0); meet('Sidonie',0); pick('venez avec moi'); pick('Marché'); bye(); cmd('sets boamisid 8','sets bosidluc 1'); vite('bofauxlu',305,'Lucien','pas eu le choix',186,(56,114))
if joue('blandine'):
    new(); cmd(*base,'sk 7 130'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); dit('deux'); dit('souvent nécessaire'); pick('Alors, courez'); bye(); cmd('sets boamibla 7','sets boblaqua 1'); vite('bogueris',306,'Evrard','plus jamais rien',179,(100,134),5,-2)
if joue('classeur'):
    new(); cmd(*base,'sets bofondc_ 1','sets boclasse 3'); go(188,133,84,1); wipe(241,1); cmd('heal'); meet('Classeur',1); dit('en route, Classeur'); pick('Rangez'); bye(); cmd('sets boamicla 5','sets boclalet 1'); vite('borecomm',307,'Cyprien','Laissez passer',176,(58,103))
print('ECHECS',FAIL)
