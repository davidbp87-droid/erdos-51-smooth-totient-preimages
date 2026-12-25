#!/usr/bin/env python3
"""Classify p=1+2^i 3^j (0<=i<=240,0<=j<=160) prime/composite with witnesses,
and emit DP items. Prime: Pocklington witness a (p-1=2^i3^j fully factored,
a^(p-1)=1, gcd(a^((p-1)/2)-1,p)=1 if i>0, gcd(a^((p-1)/3)-1,p)=1 if j>0).
Composite: Fermat witness a with a^(p-1)!=1 mod p."""
import json, math
from mpmath import mp, mpf, log
mp.dps=50
XMAX,YMAX=240,160
def classify(p,i,j):
    for a in range(2,200):
        if a>=p: break
        if pow(a,p-1,p)!=1: return -a
        if i>0 and math.gcd(pow(a,(p-1)//2,p)-1,p)!=1: continue
        if j>0 and math.gcd(pow(a,(p-1)//3,p)-1,p)!=1: continue
        return a
    return 0
items=[]; primes=[]; composites=[]
for e in range(2,XMAX+2): items.append((e-1,0,str(2**e),f"2^{e}",0))
for e in range(1,YMAX+2): items.append((1,e-1,str(3**e),f"3^{e}",1))
for i in range(XMAX+1):
    for j in range(YMAX+1):
        if (i,j) in [(0,0),(1,0)]: continue
        p=1+(1<<i)*3**j; w=classify(p,i,j)
        assert w!=0,(i,j)
        if w>0:
            primes.append([i,j,w]); items.append((i,j,str(p),f"p({i},{j})",2+len(primes)))
        else: composites.append([i,j,-w])
with open("items.txt","w") as f:
    for dx,dy,q,label,grp in items:
        f.write(f"{dx} {dy} {mp.nstr(log(mpf(q)),30)} {q} {label} {grp}\n")
json.dump({"primes":primes,"composites":composites},open("primes.json","w"))
print(f"items={len(items)} primes={len(primes)} composites={len(composites)}")
