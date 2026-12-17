"""
Z[phi] reference implementation. Integer pairs (a,b) = a*phi + b.
Every op is ADD/SUB/CMP on integers. No float. No multiplier needed for phi-steps.
"""
class Z:
    __slots__=("a","b")
    def __init__(s,a,b): s.a=a; s.b=b
    def __eq__(s,o): return s.a==o.a and s.b==o.b
    def __repr__(s): return f"({s.a},{s.b})"
    def __hash__(s): return hash((s.a,s.b))

def add(x,y): return Z(x.a+y.a, x.b+y.b)
def sub(x,y): return Z(x.a-y.a, x.b-y.b)
def neg(x):   return Z(-x.a, -x.b)
def mul(x,y):
    # (a phi+b)(c phi+d) = ac phi^2 + (ad+bc) phi + bd ; phi^2 = phi+1
    return Z(x.a*y.a + x.a*y.b + x.b*y.a, x.a*y.a + x.b*y.b)
def conj(x):  # a phi + b -> a psi + b,  psi = 1-phi
    return Z(-x.a, x.a+x.b)
def norm(x):  return -x.a*x.a + x.a*x.b + x.b*x.b

ZERO=Z(0,0); ONE=Z(0,1); PHI=Z(1,0); PSI=Z(-1,1); SQRT5=Z(2,-1)

def phi_step(x):
    """multiply by phi: (a,b) -> (a+b, a).  THE FIBONACCI STEP. ADD ONLY."""
    return Z(x.a+x.b, x.a)
def phi_unstep(x):
    """divide by phi: (a,b) -> (b, a-b).  ADD ONLY."""
    return Z(x.b, x.a-x.b)
def phi_pow(k):
    """phi^k as exact pair. ADD-only, |k| steps."""
    x = ONE
    if k>=0:
        for _ in range(k): x = phi_step(x)
    else:
        for _ in range(-k): x = phi_unstep(x)
    return x

# ---- verification ----
def fib(n):
    if n==0: return 0
    neg_=n<0; m=-n if neg_ else n
    a,b=0,1
    for _ in range(m-1): a,b=b,a+b
    r=b
    if neg_ and m%2==0: r=-r
    return r

if __name__=="__main__":
    print("=== phi_step is ADD-only and equals Fibonacci ===")
    ok=True
    for k in range(-60,61):
        p=phi_pow(k); e=Z(fib(k),fib(k-1))
        if p!=e: ok=False; print(f"  FAIL k={k}: {p} != {e}")
    print(f"  phi^k == (F(k),F(k-1)) for k=-60..60 : {ok}")

    print("\n=== norm identity: N(phi^k) = (-1)^k ===")
    ok=all(norm(phi_pow(k))==(-1)**k for k in range(-60,61))
    print(f"  N(phi^k)==(-1)^k for k=-60..60 : {ok}")

    print("\n=== the trinary IS the norm value set ===")
    print(f"  N=-1 face : phi^1  = {PHI}   N={norm(PHI)}")
    print(f"  N= 0 face : origin = {ZERO}  N={norm(ZERO)}")
    print(f"  N=+1 face : phi^0  = {ONE}   N={norm(ONE)}")
    zeros=[(a,b) for a in range(-40,41) for b in range(-40,41) if norm(Z(a,b))==0]
    print(f"  elements with N=0 in [-40,40]^2 : {zeros}   (origin unique)")

    print("\n=== e^(i pi) = -1 is an EXACT integer pair ===")
    e_ipi = sub(phi_pow(-1), phi_pow(1))
    print(f"  phi^-1 - phi^+1 = {phi_pow(-1)} - {phi_pow(1)} = {e_ipi}")
    print(f"  == (0,-1) ? {e_ipi==Z(0,-1)}   N={norm(e_ipi)}")

    print("\n=== sqrt(5) = 2phi-1 exact ===")
    print(f"  (2,-1)^2 = {mul(SQRT5,SQRT5)}  == (0,5)? {mul(SQRT5,SQRT5)==Z(0,5)}")
    print(f"  N(sqrt5) = {norm(SQRT5)}")

    print("\n=== F_n from the ring: (phi^n - psi^n)/sqrt5 ===")
    def psi_pow(k):
        x=ONE
        for _ in range(abs(k)): x=mul(x,PSI)
        return x
    ok=True
    for n in range(1,15):
        d=sub(phi_pow(n), psi_pow(n))
        num=mul(d, conj(SQRT5))
        den=norm(SQRT5)   # -5
        if num.a%den or num.b%den: ok=False; continue
        q=Z(num.a//den, num.b//den)
        if q!=Z(0,fib(n)): ok=False; print(f"  n={n} -> {q} expect (0,{fib(n)})")
    print(f"  F_n derived from ring, n=1..14 : {ok}")

    print("\n=== sqrt(phi) NOT in ring (the FIRE threshold = the exit) ===")
    hit=[(a,b) for a in range(-60,61) for b in range(-60,61) if mul(Z(a,b),Z(a,b))==PHI]
    print(f"  (a,b)^2 == phi solutions in [-60,60]^2 : {hit if hit else 'NONE'}")
    print(f"  N(sqrt(phi))^2 = N(phi) = {norm(PHI)}  =>  N(sqrt(phi)) = sqrt(-1) = i")
