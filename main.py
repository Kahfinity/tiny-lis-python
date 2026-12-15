import os,bisect
p='/input/'
f=os.listdir(p)[0]
o=open('/output/'+f[:-2]+'out','w')
for l in[*open(p+f)][2::2]:
 d=[]
 for n in map(int,l.split()):i=bisect.bisect_left(d,n);d[i:i+1]=[n]
 print(len(d),file=o)
