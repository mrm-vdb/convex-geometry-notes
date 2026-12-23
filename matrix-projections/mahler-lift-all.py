"""Exact all-dimension polynomial certificate for a hyperplane projection of a cube.
Run with Python 3.9+ and no dependencies. See mahler-lift.md for the proof.
"""
from collections import defaultdict
from functools import lru_cache
from math import comb

# Pack monomials a^i b^j c^k d^l e^m r^n into one integer.
# All total degrees are at most 55, below the base, so products have no carries.
base = 128
A,B,C,D,E,R = slots = tuple(base**i for i in range(6))
def exponent(k,x): return (k//x)%base
def mul(p,linear):
    o = defaultdict(int)
    for x,coef in linear.items():
        for k,v in p.items():
            o[k+x] += coef*v
    return o
def shift(p,x):
    return {k+x:v for k,v in p.items()}
def combine(*terms):
    out=defaultdict(int)
    for c,p in terms:
        for k,v in p.items():
            out[k]+=c*v
    return {k:v for k,v in out.items() if v}
def prodlin(p,variables):
    for x in variables:
        p=mul(p,x)
    return p
def prodpairs(weights):
    p={0:1}
    for i,x in enumerate(weights):
        for y in weights[:i]:
            p=mul(p,{x:2} if x==y else {x:1,y:1})
    return p
def divide(p,x,y):
    # Exact division by x-y, processing powers of x from high to low.
    out={}
    rows=[defaultdict(int) for _ in range(64)]
    for k,v in p.items():
        rows[exponent(k,x)][k]=v
    for j in range(len(rows)-1,0,-1):
        for k,v in rows[j].items():
            if v:
                out[k-x]=v
                rows[j-1][k-x+y]+=v
        rows[j].clear()
    if any(rows[0].values()):
        raise ArithmeticError('nonzero division remainder')
    return out

@lru_cache(None)
def numerator(weights):
    m=len(weights)
    # Computes integral (4/pi)*int t^2/prod(1+x^2t^2) times all pair sums.
    if m==3: return {0:2}
    indices=sorted(set(weights),key=lambda x:(weights.count(x),x))
    if len(indices)==1:
        # All weights equal. The integral is Catalan(m-2)/[4^(m-2) x^3].
        k=m*(m-1)//2
        return {(k-3)*indices[0]: (comb(2*m-4,m-2)//(m-1)) << (k-2*m+4)}
    x,y=indices[:2]
    rest=list(weights)
    rest.remove(x)
    rest.remove(y)
    def term(x,y):
        prev=numerator(tuple(sorted(rest+[x])))
        return shift(prodlin(prev,({y:2} if z==y else {y:1,z:1}
                                  for z in rest)),2*x)
    return divide(combine((1,term(x,y)),(-1,term(y,x))),x,y)

def fraction():
    weights=(A,A,B,B,C,D,E,R,R,R,R)
    p=numerator(weights)
    numerator.cache_clear()
    q=prodpairs(weights)
    def reduce(poly):
        factors={j:20**j * 33**(34-j) for j in range(6,35)}
        # Remove the common monomial a*b*r^6 and clear powers of 33.
        if any(exponent(k,A)<1 or exponent(k,B)<1 or exponent(k,R)<6
               for k in poly):
            raise ArithmeticError('common factor missing')
        return {k-A-B-6*R:v*factors[exponent(k,R)] for k,v in poly.items()}
    return reduce(p),reduce(q)

def solve(p,q,case):
    # Case 1: r<=e, use tail total r and tail cubic bound r^3.
    # Case 2: r>=e, use tail total r^2/e and tail cubic bound e*r^2.
    # L=l/h. H here denotes h times the bound on the full sum of cubes.
    T={2*x:1 for x in slots}
    h=0 if case==1 else E
    l={x+h:1 for x in slots[:5]}
    l[R if case==1 else 2*R]=1
    H={3*x+h:1 for x in slots[:5]}
    H[3*R if case==1 else 2*R+E+h]=1
    left=mul(p,T)
    middle=mul(p,H)
    right=shift(q,h)
    return combine((1,prodlin(combine((1,mul(left,l)),(-1,middle)),[l,l])),
                   (-1,prodlin(right,[{k:v for k,v in l.items() if k!=A+h},
                                      {k:v for k,v in l.items() if k!=B+h}])))

def change(p,x,y):
    # x -> x+y.
    pos=defaultdict(int)
    for k,v in p.items():
        n=exponent(k,x)
        for t in range(n+1):
            pos[k+(y-x)*t]+=comb(n,t)*v
    return {k:v for k,v in pos.items() if v}

def retain(p):
    # The next substitutions concern c,d,e,r or replace a by a+b.
    # They never change the combined degree in a,b. Blocks already having
    # nonnegative coefficients need no further processing.
    def block(k): return exponent(k,A)+exponent(k,B)
    bad={block(k) for k,v in p.items() if v<0}
    print(len(p), sum(v<0 for v in p.values()), len(bad), flush=True)
    return {k:v for k,v in p.items() if block(k) in bad}

def main():
    p,q=fraction()
    cases = [[(C,R),(D,R),(E,R),(C,D),(D,E),(A,B)],
             [(C,E),(D,E),(R,E),(C,D),(A,B)]]
    for case,steps in enumerate(cases,1):
        print('Case',case,'(terms, negative terms, blocks requiring more work)')
        s=retain(solve(p,q,case))
        for x,y in steps:
            s=retain(change(s,x,y))
        if s:
            raise ArithmeticError('negative coefficient remains')
    print('Certified both polynomial inequalities.')

if __name__=='__main__':main()
