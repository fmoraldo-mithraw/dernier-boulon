# Les fins des compagnons et de Danvers (Dsl.Follow, Make.Ends) : une capture par diapositive. Il faut subtitles=1 dans test/bench/fallout2.cfg.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
new(); go(175,82,103,0)
# tout dans le meme envoi : gl_boulon recalcule ces variables toutes les trente images
open('/tmp/f2cmd.tmp','w').write('\n'.join(['setg 87 22', 'setg 351 25', 'setg 372 36', 'setg 447 45', 'setg 341 13', 'setg 178 12', 'setg 345 34']+['slides'])+'\n'); os.rename('/tmp/f2cmd.tmp','/tmp/f2cmd')
for i in range(150):
    time.sleep(2); shot('fs%03d'%i)
    if 'slides end' in log(): break
print('diapositives',i)
