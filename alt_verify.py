#!/usr/bin/env python3
"""Independent checks: (1) Pocklington/Fermat witnesses for every candidate
p=1+2^i3^j; (2) exact-integer DP in pure Python for X<=70,Y<=45 compared
against table.txt; (3) brute-force least preimages for a<=2000 by sieve;
(4) negative control: a mutated table entry is rejected by the phi check."""
import json, math
XMAX,YMAX=240,160
data=json.load(open("primes.json"))
seen=set()
for i,j,w in data["primes"]:
    p=1+(1<<i)*3**j; seen.add((i,j))
    assert pow(w,p-1,p)==1
    if i>0: assert math.gcd(pow(w,(p-1)//2,p)-1,p)==1
    if j>0: assert math.gcd(pow(w,(p-1)//3,p)-1,p)==1
for i,j,w in data["composites"]:
    p=1+(1<<i)*3**j; seen.add((i,j))
    assert pow(w,p-1,p)!=1
assert len(seen)==(XMAX+1)*(YMAX+1)-2
print(f"witnesses PASS primes={len(data['primes'])} composites={len(data['composites'])}")
# exact DP, smaller rectangle
AX,AY=70,45
groups=[[(e-1,0,2**e) for e in range(2,AX+2)],
        [(1,e-1,3**e) for e in range(1,AY+2)]]
for i,j,w in data["primes"]:
    if i<=AX and j<=AY: groups.append([(i,j,1+(1<<i)*3**j)])
best={(0,0):1}
for grp in groups:
    snap=dict(best)
    for dx,dy,q in grp:
        for (x,y),v in snap.items():
            nx,ny=x+dx,y+dy
            if nx<=AX and ny<=AY:
                cand=v*q
                if (nx,ny) not in best or cand<best[(nx,ny)]: best[(nx,ny)]=cand
table={}
for line in open("table.txt"):
    xs,ys,ls=line.split(); table[(int(xs),int(ys))]=None if ls=="none" else int(ls)
for x in range(AX+1):
    for y in range(AY+1):
        assert table[(x,y)]==best.get((x,y)),(x,y,table[(x,y)],best.get((x,y)))
print(f"exact DP PASS rectangle X<={AX} Y<={AY}")
# brute force a<=2000
N=20000; phi=list(range(N+1))
for p in range(2,N+1):
    if phi[p]==p:
        for m in range(p,N+1,p): phi[m]-=phi[m]//p
least={}
for n in range(1,N+1):
    if phi[n]<=2000 and phi[n] not in least: least[phi[n]]=n
checked=0
for x in range(12):
    for y in range(8):
        a=(1<<x)*3**y
        if a<=2000 and a in least:
            # least preimage overall is <=20000 here since l(a)<=3a<=6000
            assert table[(x,y)]==least[a],(x,y); checked+=1
print(f"brute force PASS checked={checked}")
# negative control
def phi_of(l):
    n=l; out=1; p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0: n//=p; e+=1
            out*=p**(e-1)*(p-1)
        p+=1 if p==2 else 2
    if n>1: out*=n-1
    return out
assert phi_of(table[(10,5)]+1)!=(1<<10)*3**5
print("negative control PASS")
