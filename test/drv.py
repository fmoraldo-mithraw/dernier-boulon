import subprocess,time,os,re
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'bench'); LOG=W+'/ce.log'; ENV=dict(os.environ,DISPLAY=os.environ.get('F2DISPLAY',':7'))
def log(): return open(LOG,'rb').read().decode('latin1')
def cmd(*l,wait=0.7):
    n=len(log()); open('/tmp/f2cmd.tmp','w').write('\n'.join(l)+'\n'); os.rename('/tmp/f2cmd.tmp','/tmp/f2cmd')
    for _ in range(40):
        time.sleep(0.1)
        if not os.path.exists('/tmp/f2cmd'): break
    time.sleep(wait); t=log()[n:]; 
    for x in t.splitlines():
        if not x.startswith(('[REPLY]','[OPT]')): print('   ',x)
    return t
def key(*k,wait=0.5):
    for x in k: subprocess.run(['xdotool','key',x if x!='A' else 'shift+a'],env=ENV); time.sleep(wait)
def h(x,y): return y*200+199-x
def shot(n,crop=None):
    subprocess.run(['import','-window','root',f'{W}/{n}.png'],env=ENV)
    subprocess.run(['convert',f'{W}/{n}.png']+(['-crop',crop,'+repage'] if crop else [])+['-quality','88',f'{W}/{n}.jpg'])
    # un ecran noir ne fait echouer aucune condition : c'est ici qu'on le voit
    r=subprocess.run(['convert',f'{W}/{n}.png','-colorspace','Gray','-format','%[fx:255*mean]','info:'],capture_output=True,text=True).stdout
    if r and float(r)<3: print('!!! ecran noir',n,r[:5]); FAIL.append(('noir',n))
def options():
    t=log(); i=t.rfind('[REPLY]'); b=t[i:]; return dict((int(m[0]),m[1][2:]) for m in re.findall(r'\[OPT\] (\d+) (.*)',b)),b
def talk(x,y,e=0,near=None):
    nx,ny=near or (x+1,y+1); cmd(f'tele {h(nx,ny)} {e}',wait=0.5); n=len(log()); cmd(f'talk {h(x,y)} {e}',wait=1.5)
    for _ in range(20):
        if '[REPLY]' in log()[n:]: break
        time.sleep(0.3)
    else: print('!!! no dialogue'); return False
    time.sleep(0.8); show(); return True
def show():
    o,b=options(); print('  >>',b.splitlines()[0][8:]); 
    for k,v in o.items(): print('     ',k,v)
    if '[HIDDEN]' in b: print('!!! HIDDEN OPTIONS')
def pick(text,wait=1.2):
    o,_=options(); k=[k for k,v in o.items() if text in v]
    if not k: print('!!! no option',text,list(o.values())); return False
    print('  <<',o[k[0]]); n=len(log()); key(str(k[0]),wait=0.6)
    for _ in range(12):
        if '[REPLY]' in log()[n:]: time.sleep(0.5); break
        time.sleep(0.2)
    
    if '[REPLY]' in log()[n:]: show()
    else: print('  (fin)')
    return True
def new():
    subprocess.run([os.path.join(os.path.dirname(W),'new.sh')])
    print(log().strip()[-200:])
FAIL=[]
def gv(n,v):
    t=cmd(f'gvar {n}'); ok=f'gvar {n} = {v}\n' in t+'\n'; print('  ','OK' if ok else '!!! FAIL',n,'attendu',v); ok or FAIL.append((n,v))
def folk(e):
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): t=cmd(f'who {e}')
    return [(m[0],int(m[1]),int(m[2]),int(m[3]),int(m[4])) for m in re.findall(r'\[T\] (.*?) tile \d+ \((\d+),(\d+)\) dead (\d) hidden (\d)',t)]
BYE=re.compile(r"au revoir|laisse|plus tard|m'en vais|repasser|bonne |bon courage|\[partir|\[rester|bye|leave",re.I)
def leave():
    """ferme la conversation : la derniere reponse, ou celle qui ressemble a un au revoir si on tourne en rond"""
    if not OPEN[0]: return
    seen={}
    for k in range(14):
        n=len(log()); o,b=options()
        if not o: break
        seen[b]=seen.get(b,0)+1; last=max(o); by=[x for x in o if BYE.search(o[x])]
        key(str(last if seen[b]==1 or not by else by[(seen[b]-2)%len(by)]),wait=1)
        if '[REPLY]' not in log()[n:]: break
    else: print('!!! conversation impossible a fermer',o)
    OPEN[0]=0
def close():
    if OPEN[0]: leave()
OPEN=[0]
_pick=pick
def pick(t,wait=1.2):
    n=len(log()); r=_pick(t,wait)
    if r: OPEN[0]=1 if '[REPLY]' in log()[n:] else 0
    return r
def meet(name,e,n=0):
    close()
    f=[p for p in folk(e) if name in p[0] and not p[3] and not p[4]]
    if len(f)<=n: print('!!! nobody',name,e,folk(e)); return False
    print('== ',f[n][0],f[n][1:3]); r=talk(f[n][1],f[n][2],e); OPEN[0]=1 if r else 0; return r
def usex(x,y,e,pid,wait=1.5): 
    close(); cmd(f'tele {h(x+1,y+1)} {e}'); n=len(log()); cmd(f'use {h(x,y)} {e} {pid}',wait=wait)
    for _ in range(12):                      # a plusieurs parties a la fois, la fenetre met du temps a s'ouvrir
        if '[REPLY]' in log()[n:] or '[MSG]' in log()[n:] or 'can only look' in log()[n:]: break
        time.sleep(.25)
    if 'can only look' in log()[n:]: print('!!! pas utilisable d un clic',x,y,e); FAIL.append(('clic',x,y,e))
    if '[REPLY]' in log()[n:]: time.sleep(.6); show(); OPEN[0]=1
def go(m,x,y,e):
    """va sur une carte ; en plein combat, ou sur une machine chargee, le moteur ne part pas tout de suite : on attend, puis on recommence"""
    for t in range(4):
        close(); n=len(log()); cmd(f'goto {m} {h(x,y)} {e}',wait=4)
        for _ in range(8):
            n=len(log()); cmd('where')
            if f'map {m} ' in log()[n:]: return
            time.sleep(1)
        cmd('endcombat','heal'); key('space')
    print('!!! carte pas atteinte',m); FAIL.append(('carte',m))
def iris():
    if OPEN[0]: leave()
    n=len(log()); cmd('talkp 550',wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! no iris')
def slay(name,e,tries=10):
    """tue quelqu'un qui marche : on relit sa case a chaque essai"""
    for _ in range(tries):
        f=[p for p in folk(e) if name in p[0] and not p[3] and not p[4]]
        if not f: return True
        cmd(f'kill {h(f[0][1],f[0][2])} {e}',wait=0.2)
    print('!!! toujours en vie :',name); return False
