import os
from bisect import*
d=os.listdir('/input')[0]
a=map(int,open('/input/'+d).read().split())
f=open('/output/'+d[:-3]+'.out','w')
for _ in range(next(a)):
 s=[]
 for _ in range(next(a)):
  x=next(a);j=bisect_left(s,x);s[j:j+1]=x,
 print(len(s),file=f)
