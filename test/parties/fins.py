# Les diapositives de fin : une capture toutes les deux secondes. Il faut subtitles=1 dans test/bench/fallout2.cfg.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
new(); cmd('setg 685 17','setg 667 3','setg 654 3','setg 653 4','setg 643 5','setg 645 4','setg 661 6','setg 688 3','setg 641 3','setg 650 3','setg 351 2','setg 447 2','setg 372 3')
go(175,82,103,0); shot('v_hall2'); open('/tmp/f2cmd.tmp','w').write('slides\n'); os.rename('/tmp/f2cmd.tmp','/tmp/f2cmd')
for i in range(110):
    time.sleep(2); shot('f%02d'%i)
    if 'slides end' in log(): break
print('diapositives',i)
