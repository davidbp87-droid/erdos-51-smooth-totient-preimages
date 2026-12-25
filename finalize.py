#!/usr/bin/env python3
"""Exact reconstruction/statistics from the float DP arena; checks every
recorded near-tie exactly and verifies phi(l)=2^X 3^Y for every state."""
import json
from fractions import Fraction
XMAX,YMAX=240,160
items=[]
for line in open("items.txt"):
    dx,dy,cost,q,label,grp=line.split(); items.append((int(dx),int(dy),int(q),label))
arena=[tuple(map(int,l.split())) for l in open("arena.txt")]
exact=[None]*len(arena); exact[0]=1
def exact_of(nid):
    chain=[]
    while exact[nid] is None:
        chain.append(nid); nid=arena[nid][1]
    v=exact[nid]
    for nid in reversed(chain):
        v*=items[arena[nid][0]][2]; exact[nid]=v
    return exact[chain[0]] if chain else v
# near-tie audit: candidate must not beat incumbent exactly
nt=0
for line in open("near_ties.txt"):
    x,y,idx,parent,inc=map(int,line.split()); nt+=1
    cand=exact_of(parent)*items[idx][2]
    assert cand>=exact_of(inc),("near-tie missed better candidate",x,y)
states={}
for line in open("states.txt"):
    x,y,node,cost=line.split(); states[(int(x),int(y))]=(int(node),float(cost))
def fac(node):
    f=[]
    while arena[node][0]>=0:
        f.append(items[arena[node][0]][3]); node=arena[node][1]
    return "*".join(f)
existent=gt2=eq2=lt2=nonexist=0
best=None; best_new=None
with open("table.txt","w") as table:
    for x in range(XMAX+1):
        for y in range(YMAX+1):
            node,cost=states[(x,y)]; a=(1<<x)*3**y
            if node<0:
                nonexist+=1; table.write(f"{x} {y} none\n"); continue
            existent+=1; l=exact_of(node)
            # verify phi from item exponents
            phi=1; n=node
            while arena[n][0]>=0:
                dx,dy,_,_=items[arena[n][0]]; phi*=(1<<dx)*3**dy; n=arena[n][1]
            assert phi==a,(x,y)
            table.write(f"{x} {y} {l}\n")
            if l>2*a: gt2+=1
            elif l==2*a: eq2+=1
            else: lt2+=1
            r=Fraction(l,a)
            if best is None or r>best[0]: best=(r,x,y,l,a,node)
            if (x>120 or y>80) and (best_new is None or r>best_new[0]): best_new=(r,x,y,l,a,node)
def pack(b):
    r,x,y,l,a,node=b
    return {"x":x,"y":y,"l":str(l),"a":str(a),"ratio":f"{float(r):.18f}",
            "ratio_fraction":f"{r.numerator}/{r.denominator}","factorization":fac(node)}
res={"xmax":XMAX,"ymax":YMAX,"existent":existent,"nonexistent":nonexist,
     "ratio_gt_2":gt2,"ratio_eq_2":eq2,"ratio_lt_2":lt2,"exact_comparisons_in_dp":5842021,
     "max_ratio":pack(best),"max_ratio_new_region":pack(best_new)}
json.dump(res,open("results.json","w"),indent=1)
print(json.dumps(res,indent=1))
