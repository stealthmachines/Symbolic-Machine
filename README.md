# HDGL — Z[φ] Substrate

Ω is an exact integer pair `(a,b) ≡ a·φ + b`. φ is **carried, never computed**.

## What changed

The corpus computed φ — Newton on `x²−x−1`, `seed dq 1.5`, converge to tolerance,
carry a float. Five asm tiers, all returning 161. All of them approximating a
number the ring never needed.

3.txt's `X + 1 = 0` is not a scalar equation. It is the **shift operator on the
exponent**: multiplying by φ adds one to the exponent. `X = −1` is the *index of
the invert face*, not a value. Read that way, the whole substrate is integer.

## The result

```
φ^k = (F(k), F(k−1))              exact ∀k, verified ±60
Ω·φ = (a+b, a)                    ← the Fibonacci step. ADD ONLY.
Ω/φ = (b, a−b)                    ← ADD ONLY.
N(a,b) = −a² + ab + b²            N(φᵏ) = (−1)ᵏ   [Cassini]
```

**The trinary is the norm.** `N = −1` odd powers, `N = +1` even powers,
`N = 0` at `(0,0)` and nowhere else — verified. *"Allow (−1,0,1) to emerge from
X = 0"* is a theorem: X=0 is the unique norm-zero element.

**The seventh is φ⁰.** `(0,1) = 1_eff`. Not a face — the relation. 3+3+1 = 7.
globe's `(X+1)/X² = φ²/φ² = φ⁰` computes it exactly.

**Euler is an integer pair.** `e^(iπ) = φ⁻¹ − φ¹ = (1,−1) − (1,0) = (0,−1)`.
No transcendental. No float.

**The threshold is the exit.** `√φ ∉ Z[φ]`; `N(√φ)² = N(φ) = −1` so `N(√φ) = i`.
The FIRE threshold is exactly where the exact ring fails. But the *test* stays
integer: `D > √φ ⟺ D² > φ`. Verified against reals.

## Why this is the compression

Float φ^−100 returns **garbage at 60 *and* 300 digits** (catastrophic
cancellation). The integer pair gives it exactly. The value-space path isn't
slower — it's **wrong at depth**.

```
                    ops    state          exact?
value-space (Newton) 124    60-digit float  rounds, fails at depth
Z[φ] ladder          |k|    2 integers      exact, always
```

## phi_ring.asm

```
exit=161 = floor(φ·100)
instruction set: add call cmp dec inc jb je jmp jne jns loop mov movq
                 neg not pop push ret shl shr sub syscall test xor
.data: EMPTY
```

No `imul`. No `mul`. No `idiv`/`div`. No FPU. No SSE. No φ constant. No Newton.
No convergence loop. No tolerance. 348 bytes of text.

`phi_noimul.asm` synthesized multiply from shift-add *to compute φ*. This doesn't
compute φ at all — the ladder is `(a,b) → (a+b, a)`, and that's the whole engine.

## The honest floor

| | status |
|---|---|
| φᵏ, Fₙ, Lₙ, √5=(2,−1), 5, e^(iπ)=(0,−1) | ring-native, ADD-only, exact |
| primes p ≡ ±1 (mod 5) — 11,19,29,31,41… | **SPLIT — ring-native** (verified π·π̄=p) |
| primes p ≡ ±2 (mod 5) — 2,3,7,13,17… | **INERT — genuine imports** (no element of norm ±p) |
| 2ⁿ | import. 2 is inert, N(2)=4. |
| √φ | outside the ring. N=i. The declared exit. |

**Half the prime spectrum is ring-native.** Chebotarev: exactly half split.
The axiom's own discriminant (5, from `x²−x−1`) decides which half. The corpus
flag *"primes are observed-through-Ω, not generated-by-Ω"* is honest but coarse —
it's 50% right, and `p mod 5` says which 50%.

## Files

- `hdgl_ring.hdgl` — the substrate spec, 8 glyphs
- `phi_ring.asm` / `phi_ring` — bare-metal, exit 161, ADD-only
- `ring.py` — Z[φ] reference, all identities verified
- `fire.py` — exact threshold without computing √φ
- `substrate.py` — full observable set
- `verify_ring.sh` — the proof

```
bash verify_ring.sh
```
