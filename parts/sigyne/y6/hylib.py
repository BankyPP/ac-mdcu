# from hylib import groups,out · GR=groups("<tag>") → {เลขกลุ่มใน hydump: [keys]} · out(slug, obj) เขียน si/data_obgyn/sum_mcq_<slug>.js
import subprocess,json,re,sys,os
R=os.path.abspath(os.path.dirname(__file__)+'/../../..')
def groups(tag):
    s=open(R+'/parts/sigyne/y6/hydump.py').read().split("print(f'# {t}")[0]
    sys.argv=['x',tag];os.chdir(R);g={};exec(s,g);return {i:x['k'] for i,x in enumerate(g['G'],1)}
def out(slug,o,mode='mcq'):
    n=[k for g in o['groups'] for x in g['sections'] for k in x['members']]
    open(f'{R}/si/data_obgyn/sum_{mode}_{slug}.js','w').write('SUMM.push('+json.dumps(o,ensure_ascii=False,indent=1)+');\n');print('members',len(n),'unique',len(set(n)))
