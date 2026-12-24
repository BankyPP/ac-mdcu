# python3 kit78/left.py <DIR> → จำนวนข้อที่แก้แล้ว/เหลือ ต่อชุด + key ถัดไป 10 ข้อ
import json,glob,subprocess,sys,collections
d=sys.argv[1];o='/tmp/all_'+d+'.json';subprocess.run(['node','kit78/dump.js',d,o],check=True,stdout=subprocess.DEVNULL)
A=json.load(open(o));D={k for f in glob.glob(f'parts/explain/{d}/zq*.json') for k in json.load(open(f))}
c=collections.OrderedDict()
for k in A:
  g='|'.join(k.split('|')[:2]);c.setdefault(g,[0,0]);c[g][k in D]+=1
for g,(l,n) in c.items():print(g,'แก้แล้ว',n,'เหลือ',l)
print('รวมแก้แล้ว',len(D&set(A)),'/',len(A));print('ถัดไป:',[k for k in A if k not in D][:10])
