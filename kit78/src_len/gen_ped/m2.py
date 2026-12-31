import sys;sys.path.insert(0,'/home/claude/ac-mdcu/kit78');import pm
O={}
for f in ('/tmp/m2a.py','/tmp/m2b.py','/tmp/m2c.py'):
    n={};exec(open(f).read(),n);O.update(n['O'])
if len(sys.argv)>1:exec(open(sys.argv[1]).read())
pm.gen('/home/claude/ped.json','data_ped','PED78A_02','MDCU78|RoA|',O)
