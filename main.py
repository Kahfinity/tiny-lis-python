import os,bisect
p='/input/'
f=os.listdir(p)[0]
o=open('/output/'+f[:-2]+'out','w')
for l in[*open(p+f)][2::2]:
 d=[]
 for x in map(int,l.split()):i=bisect.bisect_left(d,x);d[i:i+1]=[x]
 print(len(d),file=o)
