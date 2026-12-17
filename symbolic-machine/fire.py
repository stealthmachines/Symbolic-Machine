"""
THE FIRE THRESHOLD, DONE IN THE RING.
DIGITAL := [ D > sqrt(phi) ].  sqrt(phi) is NOT in Z[phi].
But the COMPARISON is:  D > sqrt(phi)  <=>  D^2 > phi   (for D > 0).
D^2 IS in the ring. phi IS in the ring.
=> the threshold TEST stays integer even though the threshold VALUE does not.
"""
from ring import Z, add, sub, mul, norm, phi_pow, phi_step, PHI, ONE, ZERO
from decimal import Decimal, getcontext
getcontext().prec=60

# real phi for cross-check only
x=Decimal("1.5")
for _ in range(400):
    xn=1+1/x
    if abs(xn-x)<Decimal(10)**-45: break
    x=xn
PHI_R=x
SQRT_PHI_R=PHI_R.sqrt()
def real(z): return Decimal(z.a)*PHI_R + Decimal(z.b)

def gt_sqrt_phi(D):
    """
    Ring-exact test of D > sqrt(phi), for D with real value > 0.
    D > sqrt(phi)  <=>  D^2 > phi  <=>  D^2 - phi  has positive real value.
    Sign of (a phi + b) determined WITHOUT float:
      a phi + b > 0 ?  phi is irrational, a,b integers.
      if a==0: sign = sign(b)
      if a>0 : a phi + b > 0  <=>  phi > -b/a  <=> compare via 2a*phi = a(1+sqrt5)
               a phi + b > 0 <=> a + 2b > -a*sqrt5 ... use: (2b+a)^2 vs 5a^2 with signs
    Cleanest exact sign: let s = 2b + a. Then a phi + b = (a*sqrt5 + s)/2.
      sign( a*sqrt5 + s ):
        if a>=0 and s>=0 -> +   (unless both 0)
        if a<=0 and s<=0 -> -
        else compare 5a^2 vs s^2
    """
    D2 = mul(D,D)
    d  = sub(D2, PHI)          # D^2 - phi, exact in ring
    return sign(d) > 0

def sign(z):
    """exact sign of a*phi + b, integer arithmetic only"""
    a,b = z.a, z.b
    if a==0 and b==0: return 0
    s = 2*b + a                 # a phi + b = (a*sqrt5 + s)/2
    if a>=0 and s>0: return 1
    if a>0 and s>=0: return 1
    if a<=0 and s<0: return -1
    if a<0 and s<=0: return -1
    # mixed signs: compare a*sqrt5 vs -s  ->  5a^2 vs s^2
    lhs = 5*a*a; rhs = s*s
    if lhs==rhs: return 0
    if a>0:  return 1 if lhs>rhs else -1
    else:    return -1 if lhs>rhs else 1

print("=== EXACT SIGN, no float ===")
tests=[Z(0,1),Z(0,-1),Z(1,0),Z(1,-1),Z(1,-2),Z(-1,2),Z(2,-3),Z(3,-5),Z(-3,5),Z(1,-1618),Z(1000,-1618)]
ok=True
for z in tests:
    s=sign(z); r=real(z)
    rs = 0 if abs(r)<Decimal(10)**-40 else (1 if r>0 else -1)
    good = s==rs
    ok &= good
    print(f"  {str(z):12s} sign={s:+d}  real={str(r)[:22]:24s} {good}")
print(f"  ALL: {ok}")

print("\n=== FIRE: D > sqrt(phi) tested WITHOUT computing sqrt(phi) ===")
ok=True
for k in range(-4,6):
    D = phi_pow(k)
    ring_fire = gt_sqrt_phi(D)
    real_fire = real(D) > SQRT_PHI_R
    good = ring_fire==real_fire
    ok &= good
    print(f"  phi^{k:+d} = {str(D):10s} real={str(real(D))[:14]:16s} ring_fire={ring_fire!s:5s} real_fire={real_fire!s:5s} {good}")
print(f"  ALL AGREE: {ok}")
print()
print("  *** the threshold VALUE leaves the ring (sqrt(phi), N=i) ***")
print("  *** the threshold TEST stays in the ring: D^2 > phi, integer ***")
print("  *** FIRE is exact. ADD/MUL/CMP on integers. No float anywhere. ***")
