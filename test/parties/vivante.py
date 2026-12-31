# Depotville vivante : la reputation, les six suites (src/Aftermath.cs, src/Echo.cs), l'homme du nord, le sherif en uniforme, les appels, et les remarques des anciens compagnons. vivante:suites, vivante:gens, vivante:avis.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
QUI=os.environ.get('NOM','vivante').split('_')[-1]
def joue(n): return QUI in ('vivante',n) or n=='avis' and QUI in ('avisi','avisb','avisc')
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
D={1:(num('depot1'),92,100),2:(num('depot2'),100,100),3:(num('depot3'),98,101)}
def va(k,x=None,y=None): m,a,b=D[k]; go(m,x or a,y or b,0); time.sleep(1.5)
def la(nom): return [q for q in folk(0) if nom in q[0] and not q[4]]
def rep(c,v): sv('borep%s_'%c,v)
if joue('suites'):
    new(); cmd('stat 3 9','give 41 500')
    def suite(cle,k,sets,photo,x,y,attend=None):
        print('=== '+cle); cmd(*sets,wait=.6); va(3); cmd('days 5',wait=1.5); n=len(log()); va(k,x,y); sv(cle,1); print('   ',[l for l in log()[n:].split('\n') if '[MSG]' in l][-3:]); shot('vi_'+photo)
        if attend: print('   ',[q for q in folk(0) if q[1:3] in attend]); check(all(any(q[1:3]==a for q in folk(0)) for a in attend),cle+' : ils sont la')
    suite('boecpike',2,('sets bosoif__ 1','sets bofoule_ 3'),'pike',134,121,[(134,116)])
    suite('boecruba',1,('sets boevades 1',),'ruban',100,84)
    suite('boeccran',1,('sets boevades 0','sets bocarpay 1','sets bocarrba 1'),'crane',94,114,[(97,111)])
    suite('boecdoll',2,('sets bosoif__ 5','sets bofinsoi 1'),'dollar',103,82,[(106,79)])
    suite('boecrhum',1,('sets bofinsoi 4',),'rhume',90,83,[(89,79),(92,80),(85,78)])
    suite('boeclett',2,('sets bofinsoi 3',),'lettre',103,82)
if joue('gens'):
    new(); cmd('stat 3 9','give 41 500'); print('=== pas encore d\'homme du nord'); va(3); check(not la('Donatien'),'personne du nord'); shot('vi_hall')
    cmd('setg 685 15'); va(2); print('=== le sherif'); cmd('tele %d 0'%h(74,142),wait=1); shot('vi_sherif'); meet('Lars',0); shot('vi_sherif2'); bye()
    va(3); check(len(la('Donatien'))==1,'l\'homme du nord est la'); meet('Donatien',0); shot('vi_nord'); dit('rester'); shot('vi_nord2'); dit('Restez, alors'); dit('50 dollars'); shot('vi_nord3'); dit('Bonne'); bye(); rep('jt',5)
    meet('Marjorie',0); check('du nord' in opts(),'Marjorie en parle'); dit('du nord'); shot('vi_marjo'); dit('attention'); bye()
    print('=== bien vus'); cmd('sets borepjt_ 60',wait=1.5); meet('Marjorie',0); dit('me cherchiez'); shot('vi_marjo2'); dit('Se lever'); bye()
    va(2); time.sleep(3); shot('vi_accueil')
    print('=== mal vus'); cmd('sets borepjt_ -30',wait=2); meet('Corrigan',0); shot('vi_froid'); bye(); cmd('sets borepjt_ -60',wait=2); time.sleep(1); n=len(log()); m=[q for q in folk(0) if 'Corrigan' in q[0]][0]; cmd('talk %d 0'%h(m[1],m[2]),wait=1.5); shot('vi_banni'); check('[REPLY]' not in log()[n:],'il ne parle plus'); meet('Hélène',0); check(len(opts())>5,'la maire parle toujours'); bye()
if joue('avis'):
    def lieux(nom,pid,question):
        for m,x,y in (('depot2',100,100),('pompe',105,110),('campkh',103,99),('source',98,112),('carrie3',62,110),('gue',62,111)):
            go(num(m),x,y,0); time.sleep(1); cmd('endcombat','heal'); mate(pid); dit(question); shot('vi_%s_%s'%(nom,m)); print('   ',[l for l in log().split('\n') if '>>' in l][-1:]); pick('autrement')
            bye()
    if QUI in ('vivante','avis'): new(); cmd('stat 3 9','sets bosidoni 3','sets bosiddit 1','sets bocampba 1','sets bokhalli 1','sets bosarnai 2'); go(178,92,108,0); meet('Sidonie',0); pick('venez avec moi'); pick('Marché'); bye(); lieux('sid',127,'travaillé par ici')
    base=('sk 14 280','sk 15 300','stat 1 9','stat 3 9','stat 4 9','give 41 5000','give 40 6')
    if QUI in ('vivante','avisi'): print('=== Iris'); new(); cmd(*base,'setg 680 3','setg 684 2','setg 685 1','setg 688 2','sets bovuaugu 1'); go(174,64,100,2); meet('Iris',2); pick('êtes morte'); pick("tombée dans l'escalier"); dit("C'est bien pour ça que personne"); bye(); lieux('iri',550,'les fiches de l')
    if QUI in ('vivante','avisb'): print('=== Blandine'); new(); cmd(*base,'sk 7 130'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); dit('deux'); dit('souvent nécessaire'); pick('Alors, courez'); bye(); lieux('bla',131,'de cet endroit')
    if QUI in ('vivante','avisc'): print('=== Classeur 9'); new(); cmd(*base,'sets bofondc_ 1','sets boclasse 3'); go(188,133,84,1); wipe(241,1); cmd('heal'); meet('Classeur',1); dit('en route, Classeur'); pick('Rangez'); bye(); lieux('cla',129,'sur cet endroit')
print('ECHECS',FAIL)
