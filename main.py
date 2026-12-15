import bisect,glob
p=glob.glob('/input/*')[0]
v=iter(map(int,open(p,'rb').read().split()))
with open('/output/'+p[7:-2]+'out','w') as f:
 for _ in range(next(v)):
  a=[]
  for _ in range(next(v)):
   x=next(v);i=bisect.bisect_left(a,x)
   if i==len(a):a.append(x)
   else:a[i]=x
  f.write(f'{len(a)}\n')
