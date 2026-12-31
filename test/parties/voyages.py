# Le second voyage des quatre anciens compagnons (content/80) : Iris a Providence, Sidonie a Church-City, Blandine aux Rivets, Classeur 9 a Vis-a-Vis. voyages:sidonie n'en joue qu'un.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
QUI=os.environ.get('NOM','voyages').split(':')[-1].split('_')[-1]
def joue(n): return QUI in ('voyages',n)

def iris(): mate(550)
def approche(nom,dx=-5,dy=-4):
    w=next(((q[1],q[2]) for q in folk(0) if nom==q[0].strip() and not q[3] and not q[4]),None); check(w is not None,nom+' est la')
    if not w: return
    n=len(log()); cmd('tele %d 0'%h(w[0]+dx,w[1]+dy),wait=1)
    for _ in range(12):
        if '[REPLY]' in log()[n:]: break
        time.sleep(.5)
    ok='[REPLY]' in log()[n:]; check(ok,nom+' parle le premier'); OPEN[0]=1 if ok else 0
    if ok: time.sleep(.6); show()
def vivants(*noms): return [q[0] for q in folk(0) if any(z in q[0] for z in noms) and not q[3] and not q[4]]
def force(cle,team,nom,menace,pid,lieu,point,fin,suite,dernier,dx=-5,dy=-4):
    print('=== la meme chose, par la force :',nom); cmd('sets %s 0'%cle,'sets %s 0'%fin,'sets bopo%s 0'%(cle[2:6]+''),wait=.6); go(173,100,104,0); go(lieu,*point,0); time.sleep(2)
    w=[p for p in folk(0) if p[0].strip()==nom and not p[3] and not p[4]]; approche(nom,dx,dy); dit(menace); shot('v_f_%s1'%cle[2:6]); pick('Se battre'); OPEN[0]=0; cmd('stat 7 900','heal'); time.sleep(4); shot('v_f_%s2'%cle[2:6]); wipe(team); time.sleep(2)
    for _ in range(5):
        n=len(log()); cmd('gets '+cle,wait=.8)
        if ' = 3' in log()[n:]: break
        key('space'); time.sleep(2); cmd('endcombat','heal','hours 1'); time.sleep(3)
    sv(cle,3); cmd('heal'); mate(pid); 
    for z in suite: dit(z)
    shot('v_f_%s3'%cle[2:6]); dit(dernier); bye(); sv(fin,1)
base=('sk 14 280','sk 15 300','stat 1 9','stat 3 9','stat 4 9','give 41 5000','give 40 6')
if joue('iris'):
    new(); cmd(*base,'setg 680 3','setg 684 2','setg 685 1','setg 688 2','sets bovuaugu 1')
    print('=== Iris'); go(174,64,100,2); meet('Iris',2); pick('êtes morte'); pick("tombée dans l'escalier"); dit("C'est bien pour ça que personne"); bye(); gv(688,3)
    cmd('sets boamiris 5','sets boamijou 1','days 3',wait=2); go(173,100,104,0); iris(); shot('v_i0'); check('parle le premier' not in opts() and 'pour que je parle' not in opts(),'la romance attend'); dit('réécouté la bande'); shot('v_i1'); dit('reconnu cet homme'); shot('v_i2'); dit('On ira ensemble'); bye(); sv('boirivox',1); gv(87,1)
    go(177,60,103,0); time.sleep(2); shot('v_i3'); approche('Basset'); shot('v_i4'); dit("C'est votre voix"); shot('v_i5'); dit('Et ensuite'); shot('v_i6'); dit('à sa fille'); dit('Six cents dollars'); shot('v_i7'); dit('Ecouter, avec Iris'); shot('v_i8'); dit('Laisser Iris'); bye(); time.sleep(1); sv('bobasset',1); meet('Basset',0); shot('v_i9'); bye()
    iris(); dit('quatre minutes'); shot('v_i10'); dit('Prenez tout'); bye(); sv('boirifin',1); gv(87,12)
    force('bobasset',304,'Basset','repart avec elle',550,177,(60,103),'boirifin',('quatre minutes',),'Prenez tout')
if joue('sidonie'):
    new(); cmd(*base,'sets bosidoni 3','sets bosiddit 1'); print('=== Sidonie'); go(178,92,108,0); meet('Sidonie',0); pick('venez avec moi'); pick('Marché'); bye(); sv('bosidoni',4)
    cmd('sets boamisid 8','sets bosiajou 1','days 3',wait=2); go(173,100,104,0); mate(127); dit('rouvert le carnet'); shot('v_s1'); dit('où sont-ils'); shot('v_s2'); dit('à Church-City'); bye(); sv('bosidluc',1); gv(351,15)
    go(186,56,114,0); time.sleep(2); shot('v_s3'); approche('Lucien'); shot('v_s4'); dit('Comment est-ce'); shot('v_s5'); dit('vous êtes resté'); dit('Son associé'); shot('v_s6'); dit("C'était"); dit('Retourner une'); shot('v_s7'); dit('La reposer'); dit('gravez la date'); shot('v_s8'); dit('content d'); bye(); sv('bofauxlu',1); sv('bosidluo',1); close(); meet('Lucien',0,[q[0].strip() for q in folk(0) if 'Lucien' in q[0] and not q[3] and not q[4]].index('Lucien')); shot('v_s9'); bye()
    mate(127); dit('Church-City...'); shot('v_s10'); dit('On peut la tourner'); shot('v_s11'); dit('Fermez'); bye(); sv('bosidluf',1); gv(351,25)
    force('bofauxlu',305,'Lucien',"pas eu le choix",127,186,(56,114),'bosidluf',('Church-City...','On peut la tourner'),'Fermez')
if joue('blandine'):
    new(); cmd(*base,'sk 7 130'); print('=== Blandine'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); dit('deux'); dit('souvent nécessaire'); pick('Alors, courez'); bye(); sv('boblandi',4)
    cmd('sets boamibla 7','sets boblavra 1','sets boblaami 1','days 3',wait=2); go(173,100,104,0); mate(131); check('aucune question depuis' not in opts(),'la romance attend'); dit("quelqu'un tousse"); shot('v_b1'); dit("l'avait vu"); shot('v_b2'); dit('Je serai'); bye(); sv('boblaqua',1); gv(372,15)
    go(179,100,134,0); time.sleep(2); shot('v_b3'); approche('Evrard',5,-2); shot('v_b4'); dit('La pièce, pour'); shot('v_b5'); dit('encore là'); dit('morte debout'); shot('v_b6'); dit("jusqu'à vingt"); dit('Rendez leur'); shot('v_b7'); dit('habituer'); bye(); sv('bogueris',1); sv('boguerie',1); meet('Evrard',0); shot('v_b8'); bye()
    mate(131); dit('depuis les Rivets'); shot('v_b9'); dit('pas arrivés'); bye(); sv('boblaquf',1); gv(372,25)
    force('bogueris',306,'Evrard','plus jamais rien',131,179,(100,134),'boblaquf',('depuis les Rivets',),'pas arrivés',5,-2)
if joue('classeur'):
    new(); cmd(*base,'sets bofondc_ 1','sets boclasse 3'); print('=== Classeur 9'); go(188,133,84,1); wipe(241,1); cmd('heal'); meet('Classeur',1); dit('en route, Classeur'); pick('Rangez'); bye(); sv('boclasse',4)
    cmd('sets boamicla 5','days 2',wait=2); go(173,100,104,0); mate(129); dit('ferme mal'); shot('v_c1'); dit('A qui'); shot('v_c2'); dit('la distribuer'); bye(); sv('boclalet',1); gv(447,15); cmd('inv')
    go(176,58,103,0); time.sleep(2); shot('v_c3')
    approche('Cyprien')
    shot('v_c4'); dit('numéro 6'); shot('v_c5'); dit('pièce d'); shot('v_c6'); dit('y réfléchir'); dit('est mort. Ouvrez'); shot('v_c7'); dit('La lire tout haut'); shot('v_c8'); dit('Reprendre le reçu'); bye(); sv('borecomm',1); meet('Cyprien',0); shot('v_c9'); bye()
    mate(129); dit('Courrier distribué'); shot('v_c10'); dit('courrier en retard'); bye(); sv('boclalef',1); gv(447,25)
    force('borecomm',307,'Cyprien','Laissez passer',129,176,(58,103),'boclalef',('Courrier distribué',),'courrier en retard')
print('ECHECS',FAIL)
