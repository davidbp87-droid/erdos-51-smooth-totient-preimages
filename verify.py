#!/usr/bin/env python3
"""Verify table.txt from the definition: factor each l (its prime factors
must be 2, 3 or Pierpont primes p=1+2^i3^j), check phi(l)=2^X3^Y, and
recompute the ratio statistics in results.json."""
import json
from fractions import Fraction
primes=json.load(open("primes.json"))["primes"]
cand=sorted([2,3]+[1+(1<<i)*3**j for i,j,w in primes])
res=json.load(open("results.json"))
existent=gt2=eq2=lt2=nonexist=0; best=None; best_new=None
for line in open("table.txt"):
    xs,ys,ls=line.split(); x,y=int(xs),int(ys); a=(1<<x)*3**y
    if ls=="none":
        nonexist+=1; assert x==0 and y>0,(x,y); continue
    l=int(ls); existent+=1
    n=l; phi=1
    for p in cand:
        if p*p>n: break
        if n%p==0:
            e=0
            while n%p==0: n//=p; e+=1
            phi*=p**(e-1)*(p-1)
    if n>1: phi*=n-1  # remaining prime factor
    assert phi==a,(x,y,l,phi,a)
    if l>2*a: gt2+=1
    elif l==2*a: eq2+=1
    else: lt2+=1
    r=Fraction(l,a)
    if best is None or r>best[0]: best=(r,x,y)
    if (x>120 or y>80) and (best_new is None or r>best_new[0]): best_new=(r,x,y)
assert (existent,nonexist,gt2,eq2,lt2)==(res["existent"],res["nonexistent"],
    res["ratio_gt_2"],res["ratio_eq_2"],res["ratio_lt_2"])
assert best[1:]==(res["max_ratio"]["x"],res["max_ratio"]["y"])
assert best_new[1:]==(res["max_ratio_new_region"]["x"],res["max_ratio_new_region"]["y"])
print(f"verify PASS existent={existent} nonexist={nonexist} gt2={gt2} eq2={eq2} lt2={lt2} "
      f"max_ratio={float(best[0]):.18f} at {best[1:]}")
