from bisect import*
import os
f,=os.scandir('/input')
*l,=map(int,open(f).read().split())
a=open(f'/output/{f.name[:-2]}out','w').write;i=1
while l[i:]:
 n=[]
 for s in l[i+1:(i:=i+l[i]+1)]:w=bisect(n,s-1);n[w:w+1]=s,
 a(f'{len(n)}\n')
