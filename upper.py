"""Upper-bound witnesses: for each n, find a cover of C_n^k by t equivalence layers
(t=m+1 if (k+1)|n else m+2), check it independently, and save it.
Usage: python3 upper.py k nmin nmax"""
import sys, json, os, time
from eqsat import solve
from verify_witness import check
k=int(sys.argv[1]); lo,hi=int(sys.argv[2]),int(sys.argv[3]); N=k+1; m=N.bit_length()-1
os.makedirs('witness',exist_ok=True)
failed=False
for n in range(lo,hi+1):
    t=m+1 if n%N==0 else m+2
    t0=time.time(); r,layers=solve(n,k,t)
    ok=r and check(n,k,layers,t)
    if ok:
        with open('witness/k%d_n%d.json'%(k,n),'w') as fh: json.dump(layers,fh)
    else: failed=True
    print('k=%d n=%d t=%d %s %.1fs'%(k,n,t,'VERIFIED' if ok else 'FAIL',time.time()-t0),flush=True)
sys.exit(1 if failed else 0)
