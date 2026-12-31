# "Rangez votre arme." a un compagnon : elle quitte sa main, on la voit dans son sac a l'echange, et la reponse disparait ; puis un combat, ou il la reprend. desarme:sid, desarme:bla
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
QUI=os.environ.get('NOM','desarme_sid').split('_')[-1]
new(); cmd('stat 3 9','stat 1 9','sk 7 130','give 41 500','sets bosidoni 3','sets bosiddit 1')
if QUI=='bla': pid=131; go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); dit('deux'); dit('souvent nécessaire'); pick('Alors, courez'); bye()
else: pid=127; go(178,92,108,0); meet('Sidonie',0); pick('venez avec moi'); pick('Marché'); bye()
go(173,100,104,0); time.sleep(2); shot('de_%s_0'%QUI)
mate(pid); dit('une consigne'); check('Rangez votre arme' in opts(),'elle tient une arme'); shot('de_%s_1'%QUI); dit('Rangez votre arme'); shot('de_%s_2'%QUI); dit('Montrez-moi'); time.sleep(2); shot('de_%s_3'%QUI); key('Escape'); time.sleep(1); bye(); bye()
time.sleep(1); shot('de_%s_4'%QUI); mate(pid); dit('une consigne'); check('Rangez votre arme' not in opts(),'la main est vide'); pick('Non, rien') ; bye()
print('ECHECS',FAIL)
