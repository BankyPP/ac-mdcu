import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from dq import *
D=load();pre=sys.argv[1]
print(' '.join(str(i) for i,k in enumerate(k for k in A if k.startswith(pre)) if k not in D and not srcs(D,k)))
