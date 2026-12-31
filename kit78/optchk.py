import subprocess,sys,importlib,re
def run(pref,mod,cut=300):
    O=importlib.import_module(mod).O
    t=subprocess.run(['python3','/home/claude/ac-mdcu/kit78/pm.py','/home/claude/ped.json',pref,'0','200'],capture_output=True,text=True).stdout
    cur=None
    for l in t.split('\n'):
        if l.startswith('@'): cur=int(l[1:].split()[0])
        if l.startswith('S:') and len(l.encode())>0 and len(l)>cut:
            q,_,o=l.rpartition(' | ')
            print('@%d %s\n   Y: %s'%(cur,re.sub(r'^.*(.{110})$',r'\1',q)+' | '+o[:420],re.sub('</?b>','*',O[cur].get('y','-')) if cur in O else 'NA'))
for a in sys.argv[1:]:
    p,m=a.split('=');print('==',m);run(p,m)
