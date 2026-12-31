import subprocess,sys,re
t=subprocess.run(['python3','/home/claude/ac-mdcu/kit78/pm.py','/home/claude/ped.json',sys.argv[1],sys.argv[2],sys.argv[3]],capture_output=True,text=True).stdout
for l in t.split('\n'):
    if l.startswith('W:'):continue
    if l.startswith('S:'):
        q,_,o=l.rpartition(' | ')
        if len(q)>300:q=q[:170]+'…'+q[-130:]
        o=' / '.join(x[:52] for x in o.split(' / '))
        print(q+' | '+o)
    elif l.startswith('Y:'):print(l[:240])
    elif l.startswith('s:'):print(' / '.join(l.split(' / '))[:210])
    else:print(l[:210])
