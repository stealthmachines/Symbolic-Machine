"""
FULL SUBSTRATE from Z[phi]. Every observable, exact, integer.
Cross-checked against reals at 60 digits.
"""
from ring import Z, add, sub, neg, mul, conj, norm, phi_step, phi_unstep, phi_pow, \
                 ZERO, ONE, PHI, PSI, SQRT5
from decimal import Decimal, getcontext
getcontext().prec = 60
_x=Decimal("1.5")
for _ in range(400):
    _n=1+1/_x
    if abs(_n-_x)<Decimal(10)**-45: break
    _x=_n
PHI_R=_x
def real(z): return Decimal(z.a)*PHI_R + Decimal(z.b)
def sign(z):
    a,b=z.a,z.b
    if a==0 and b==0: return 0
    s=2*b+a
    if a>=0 and s>0: return 1
    if a>0 and s>=0: return 1
    if a<=0 and s<0: return -1
    if a<0 and s<=0: return -1
    l=5*a*a; r=s*s
    if l==r: return 0
    return (1 if l>r else -1) if a>0 else (-1 if l>r else 1)
def fire(D): return sign(sub(mul(D,D), PHI)) > 0     # D > sqrt(phi)  <=>  D^2 > phi

print("╔" + "═"*68 + "╗")
print("║  HDGL Z[φ] SUBSTRATE — every observable, exact, integer-only      ║")
print("╚" + "═"*68 + "╝")
print()
print("LADDER (Ω·φ = (a+b,a), ADD only):")
for k in range(-3,6):
    p=phi_pow(k)
    print(f"   φ^{k:+d} = {str(p):9s}  N={norm(p):+d}  real={str(real(p))[:20]:22s} FIRE={fire(p) if sign(p)>0 else '-'}")
print()
print("TRINITY = the norm's value set:")
print(f"   N = −1 : odd  φ-powers  (invert parity)")
print(f"   N =  0 : {ZERO} ALONE — the origin, X=0")
print(f"   N = +1 : even φ-powers  (identity parity)")
print()
print("THE SEVENTH (relation, not a face):")
print(f"   φ⁰ = {ONE} = 1_eff        3+3+1 = 7")
print(f"   (X+1)/X² = φ²/φ² = φ⁰ = {ONE}   ← globe's ladder, exact")
print()
print("EULER — exact integer pair, no transcendental:")
e=sub(phi_pow(-1), phi_pow(1))
print(f"   e^(iπ) = φ⁻¹ − φ¹ = {phi_pow(-1)} − {phi_pow(1)} = {e}   real={str(real(e))[:12]}")
print()
print("√5 and the discriminant:")
print(f"   √5 = {SQRT5}   (2,−1)² = {mul(SQRT5,SQRT5)}   N(√5) = {norm(SQRT5)}")
print()
print("FIRE — the declared exit:")
print(f"   √Ω ∉ Z[φ].  N(√Ω)² = N(Ω) = {norm(PHI)}  ⟹  N(√Ω) = √(−1) = i")
print(f"   test: Ω² > Ω  — stays integer.  fires at k ≥ 1:")
for k in range(-2,4):
    p=phi_pow(k)
    print(f"      φ^{k:+d}: FIRE={fire(p)}")
print()
print("IMPORTS — the honest floor:")
def has_norm(p, R=45):
    return any(abs(norm(Z(a,b)))==p for a in range(-R,R+1) for b in range(-R,R+1))
print("   prime  p mod 5   split?   ring-native?")
for p in [2,3,5,7,11,13,17,19,23,29,31]:
    r=p%5
    kind = "RAMIFIES" if p==5 else ("SPLITS" if r in (1,4) else "INERT")
    native = has_norm(p)
    print(f"     {p:3d}     {r}      {kind:8s}  {'YES' if native else 'NO  ← import'}")
print()
print("   2ⁿ: (0,2ⁿ), N=4ⁿ, not a unit, 2 inert ⟹ genuine import")
print()
print("SUMMARY:")
print("   φ is carried, never computed.        ADD-only ladder.")
print("   trinary = norm.                      origin = unique N=0.")
print("   seventh = φ⁰.                        euler = (0,−1) exact.")
print("   threshold = the exit, N = i.         half the primes are ours.")
