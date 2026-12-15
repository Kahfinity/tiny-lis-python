from bisect import*
import os
f=os.listdir('/input')[0]
o=open('/output/'+f[:-2]+'out','w')
for l in[*open('/input/'+f)][2::2]:
 d=[]
 for x in map(int,l.split()):i=bisect_left(d,x);d[i:i+1]=[x]
 print(len(d),file=o)
