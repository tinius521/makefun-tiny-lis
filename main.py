from bisect import bisect_left
import os
g=os.environ.get
p=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(p)[0];d=[*map(int,open(p+'/'+f).read().split())];t=d[0];i=1;r=[]
for _ in range(t):
 n=d[i];i+=1;s=[]
 for x in d[i:i+n]:
  k=bisect_left(s,x)
  if k==len(s): s.append(x)
  else: s[k]=x
 i+=n;r+=str(len(s)),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(r)+'\n')
