import glob,bisect
f=glob.glob('/input/*')[0]
o=open('/output'+f[6:-2]+'out','w')
for l in[*open(f)][2::2]:
 t=[]
 for n in map(int,l.split()):i=bisect.bisect_left(t,n);t[i:i+1]=[n]
 print(len(t),file=o)
