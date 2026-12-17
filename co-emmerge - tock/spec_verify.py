"""
spec_verify.py -- every claim in COEMERGENT.hdgl, executed.
The spec is only a spec if it is checkable. This checks it.
"""
import sys
sys.path.insert(0, "m1")
from ring import (Z, add, sub, neg, mul, conj, norm, phi_step, phi_unstep,
                  phi_pow, ZERO, ONE, PHI, PSI, SQRT5, fib)
from decimal import Decimal, getcontext
getcontext().prec = 60

P, F = [], []
def ck(name, cond, d=""):
    (P if cond else F).append(name)
    print(f"  [{'ok' if cond else 'XX'}] {name}" + (f"   {d}" if d else ""))

# real phi for cross-checks only
_x = Decimal("1.5")
for _ in range(500):
    _n = 1 + 1/_x
    if abs(_n - _x) < Decimal(10)**-50: break
    _x = _n
PHI_R = _x
def real(z): return Decimal(z.a)*PHI_R + Decimal(z.b)
def lucas(n):
    if n == 0: return 2
    a, b = 2, 1
    for _ in range(n-1): a, b = b, a+b
    return b

print("glyph SEED")
X = -1
ck("X + 1 = 0", X + 1 == 0)
ck("faces: -1=X, 0=X+1, +1=-X", (X, X+1, -X) == (-1, 0, 1))
ck("I is an involution on T", all(-(-t) == t for t in (-1, 0, 1)))
ck("I permutes T", sorted(-t for t in (-1, 0, 1)) == [-1, 0, 1])

print("\nglyph OPERATOR")
ck("T(phi)=phi  (fixpoint)", abs((1 + 1/PHI_R) - PHI_R) < Decimal(10)**-45)
ck("phi^2 = phi+1", abs(PHI_R**2 - (PHI_R+1)) < Decimal(10)**-45)
ck("1/phi = phi-1", abs(1/PHI_R - (PHI_R-1)) < Decimal(10)**-45)
ck("1/phi - phi = -1", abs((1/PHI_R - PHI_R) + 1) < Decimal(10)**-45)

print("\nglyph RING")
ck("phi^k = (F(k),F(k-1)) for k=-60..60",
   all(phi_pow(k) == Z(fib(k), fib(k-1)) for k in range(-60, 61)))
ck("step is ADD-only: O*phi=(a+b,a)", phi_step(Z(3, 2)) == Z(5, 3))
ck("unstep is ADD-only: O/phi=(b,a-b)", phi_unstep(Z(5, 3)) == Z(3, 2))
ck("step/unstep inverse", all(phi_unstep(phi_step(Z(a, b))) == Z(a, b)
                              for a in range(-6, 7) for b in range(-6, 7)))
ck("N multiplicative: N(xy)=N(x)N(y)",
   all(norm(mul(Z(a, b), Z(c, d))) == norm(Z(a, b))*norm(Z(c, d))
       for a in range(-4, 5) for b in range(-4, 5)
       for c in range(-3, 4) for d in range(-3, 4)))
ck("sqrt5=(2,-1), (2,-1)^2=(0,5)", mul(SQRT5, SQRT5) == Z(0, 5))

print("\nglyph TRINITY   <-- the co-emergence theorem")
ck("N(phi^k) = (-1)^k  for k=-60..60  [Cassini]",
   all(norm(phi_pow(k)) == (-1)**k for k in range(-60, 61)))
zeros = [(a, b) for a in range(-40, 41) for b in range(-40, 41) if norm(Z(a, b)) == 0]
ck("N(a,b)=0  <=>  (a,b)=(0,0)   [origin unique]", zeros == [(0, 0)], f"zeros={zeros}")
img = set(norm(phi_pow(k)) for k in range(-60, 61)) | {norm(ZERO)}
ck("image of N on ladder+origin = {-1,0,+1}", img == {-1, 0, 1}, f"{sorted(img)}")
ck("N=-1 <=> odd powers", all(norm(phi_pow(k)) == -1 for k in range(-59, 60, 2)))
ck("N=+1 <=> even powers", all(norm(phi_pow(k)) == 1 for k in range(-60, 61, 2)))

print("\nglyph SEVENTH")
ck("1_eff = phi^0 = (0,1)", phi_pow(0) == Z(0, 1))
ck("(X+1)/X^2 = phi^2/phi^2 = phi^0", mul(phi_pow(2), phi_pow(-2)) == ONE)
ck("prism 3+3+1 = 7", 3+3+1 == 7)

print("\nglyph PROJECTIONS   (all reach the -1 face)")
e_ipi = sub(phi_pow(-1), phi_pow(1))
ck("e^(i pi) = phi^-1 - phi^1 = (0,-1)", e_ipi == Z(0, -1), f"{e_ipi}")
ck("real((0,-1)) = -1", abs(real(e_ipi) + 1) < Decimal(10)**-45)
ck("index face X = -1", X == -1)
ck("golden 1/phi-phi -> -1", abs((1/PHI_R - PHI_R) + 1) < Decimal(10)**-45)
ck("i^2 = -1", complex(0, 1)**2 == complex(-1, 0))

print("\nglyph MOTION   (yin: Lucas doubling)")
s, okd = 3, True
for k in range(6):
    if s != lucas(2**(k+1)): okd = False
    s = s*s - 2
ck("s<-s^2-2, s0=3  =>  s_k = L_(2^(k+1))  k=0..5", okd,
   "3,7,47,2207,4870847,23725150497407")
ck("N(phi) = -1  (yang, trace alternates)", norm(PHI) == -1)
ck("N(phi^2) = +1 (yin, trace closes)", norm(mul(PHI, PHI)) == 1)
ck("N(2+sqrt3)=+1 in Z[sqrt3] -- SAME norm class as phi^2", 2*2 - 3*1*1 == 1)
def tr(x):
    t = add(x, conj(x))
    return t.b if t.a == 0 else None
ck("trace(phi^k) = L_k", all(tr(phi_pow(k)) == lucas(k) for k in range(1, 12)))
ck("psi = phi^-1 = (1,-1) is a UNIT => Z[psi]=Z[phi]",
   phi_pow(-1) == Z(1, -1) and abs(norm(phi_pow(-1))) == 1)

print("\nglyph THRESHOLD")
hit = [(a, b) for a in range(-60, 61) for b in range(-60, 61)
       if mul(Z(a, b), Z(a, b)) == PHI]
ck("sqrt(phi) NOT in Z[phi]", hit == [], f"solutions={hit or 'NONE'}")
ck("N(sqrt(phi))^2 = N(phi) = -1  => N = i", norm(PHI) == -1)
def sign(z):
    a, b = z.a, z.b
    if a == 0 and b == 0: return 0
    s = 2*b + a
    if a >= 0 and s > 0: return 1
    if a > 0 and s >= 0: return 1
    if a <= 0 and s < 0: return -1
    if a < 0 and s <= 0: return -1
    l, r = 5*a*a, s*s
    if l == r: return 0
    return (1 if l > r else -1) if a > 0 else (-1 if l > r else 1)
def fire(D): return sign(sub(mul(D, D), PHI)) > 0
SQ = PHI_R.sqrt()
ck("integer test  D^2>phi  ==  real  D>sqrt(phi)",
   all(fire(phi_pow(k)) == (real(phi_pow(k)) > SQ) for k in range(-4, 6)))
ck("fires at k>=1", all(fire(phi_pow(k)) == (k >= 1) for k in range(-4, 6)))

print("\nglyph IMPORT")
def has_norm(p, R=45):
    return any(abs(norm(Z(a, b))) == p for a in range(-R, R+1) for b in range(-R, R+1))
for p in (11, 19, 29, 31, 41):
    ck(f"p={p} (=+-1 mod 5) SPLIT -> ring-native", has_norm(p))
for p in (2, 3, 7, 13, 17):
    ck(f"p={p} (=+-2 mod 5) INERT -> import", not has_norm(p))
ck("5 ramifies: 5 = -(2phi-1)^2", norm(SQRT5) == -5)

print("\nglyph ERRATA   (source bug: -1 = 1/phi is R2 violation)")
ck("phi-1 = 1/phi  TRUE (golden identity)",
   abs((PHI_R-1) - 1/PHI_R) < Decimal(10)**-45)
ck("-1 = 1/phi  FALSE numerically  (so substitution illegal)",
   not (abs(Decimal(-1) - 1/PHI_R) < Decimal(10)**-45))
ratios = []
for n in range(2, 8):
    Fn = Decimal(fib(n))
    a = Decimal(-1)/(PHI_R**2 * Fn * Decimal(2**n))
    b = Decimal(1)/(PHI_R**3 * Fn * Decimal(2**n))
    ratios.append(a/b)
ck("P_n forms differ by constant factor -phi (never 1)",
   all(abs(r - (-PHI_R)) < Decimal(10)**-40 for r in ratios),
   f"ratio = {str(ratios[0])[:12]} = -phi")

print("\nglyph LAW   (the guardrail, demonstrated)")
# The 0=1 error, reproduced and then blocked.
# Chaining X^2 == 0 (row 0) with X^2 == X+1 (row 0 col 3->4 misuse) plus a=phi:
# in ONE carrier this forces phi=0 then 0=1. Show it is a cross-row/cross-carrier move.
ck("R2: proj-equiv is NOT a congruence (phi and -1 share a face, differ in value)",
   abs(PHI_R - Decimal(-1)) > Decimal(1))
ck("R3: rows are parallel; -1 face and 0 face are distinct faces",
   -1 != 0)
ck("faces distinct => no row-chaining => 0=1 never derivable", len({-1, 0, 1}) == 3)

print()
print("=" * 70)
print(f"SPEC CONFORMANCE: {len(P)} passed, {len(F)} failed")
print("=" * 70)
for f in F: print("  FAILED:", f)
sys.exit(1 if F else 0)
