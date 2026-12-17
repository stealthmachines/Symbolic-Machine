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

## Repository Structure

| Folder | Core Files | Primary Role & Stage |
| :--- | :--- | :--- |
| **`symbolic-machine`** | `README.md`, `phi_ring.asm`, `hdgl_ring.hdgl`, `ring.py`, `fire.py`, `substrate.py`, `build.sh`, `verify_ring.sh` | **Foundational Z[φ] Ring Reference.** Contains the full baseline substrate (`ring.py`, `substrate.py`), the `FIRE` threshold exit test (`fire.py`), and the 348-byte ADD-only bare-metal `phi_ring.asm` implementation. |
| **`symbolic-machine1`** | `hdgl.asm`, `hdgl.hdgl`, `build.sh`, `verify.sh` | **Minimalist HDGL Core Consolidation (v1).** Strips away the Python reference scripts and narrows the implementation down to a unified `hdgl.asm` assembly engine and `hdgl.hdgl` specification. |
| **`symbolic-machine2`** | `hdgl.asm`, `hdgl.hdgl`, `build.sh`, `verify.sh` | **Minimalist HDGL Core Revision (v2).** Keeps the exact same four-file footprint as `symbolic-machine1`, providing an internal refinement of the assembly and HDGL logic without adding new modules. |
| **`symbolic-machine3`** | `hdgl.asm`, `hdgl.hdgl`, `hdgl_yin.hdgl`, `build.sh`, `verify.sh` | **Dual / Yin-Phase Expansion (v3).** Builds on the `v1`/`v2` core by introducing `hdgl_yin.hdgl`, adding the inverse/dual (`Yin`) phase specification alongside the primary `hdgl.hdgl` layer. |
| **`co-emmerge - tock`** | `COEMERGENT.hdgl`, `ring.py`, `spec_verify.py` | **Co-Emergent Synchronization ("Tock") Branch.** A separate Python-verified specification track (`COEMERGENT.hdgl` + `spec_verify.py`) built on top of `ring.py` to model co-emergent state transitions and clock ticks ("tock"). |

### Key Structural Progression

* **From Reference Proof to Bare Metal (`symbolic-machine` → `symbolic-machine1`):** `symbolic-machine` pairs the Python mathematical verification suite (`ring.py`, `fire.py`, `substrate.py`) with `phi_ring.asm`, whereas `symbolic-machine1` removes the Python layer and transitions into a standalone `hdgl.asm` / `hdgl.hdgl` build.
* **Adding Polarity & Inversion (`symbolic-machine2` → `symbolic-machine3`):** Following the internal refinement in `symbolic-machine2`, `symbolic-machine3` introduces `hdgl_yin.hdgl` to represent dual/inverse state mechanics alongside the primary HDGL spec.
* **Parallel Specification Sandbox (`co-emmerge - tock`):** Instead of using `build.sh` and assembly, this directory pairs `ring.py` with `COEMERGENT.hdgl` and `spec_verify.py` to verify higher-level co-emergent behavior.

# The following was contrived after-the-fact, months later in fact by a bot no less, and therefore it is not only apart from my own evolutionary process, it is subject to error, but at the time of this writing I thought "it really ties the rooms together when skimmed, how lovely, how quaint.."

## Blueprint vs. Substrate Evolution

This implementation evolves directly from the single-register macro blueprint published in [**HDGL Expressed as One Glyph** (Post #17, Nov 8, 2026)](https://zchg.org/t/hdgl-expressed-as-one-glyph/1039/17).

| Dimension | [Forum Post #17 (Nov 8, 2026)](https://zchg.org/t/hdgl-expressed-as-one-glyph/1039/17) | [`Symbolic-Machine` Repo](./README.md) | What Evolved |
| :--- | :--- | :--- | :--- |
| **Core State** | Single 8-byte register `Ω rq 1` (`org 0`) holding an implicit field that converges to `φ`. | Exact integer pair `(a, b) ≡ a·φ + b` in `ℤ[φ]` (2 integers). | Splits the single abstract register into two concrete integers so `φ` is **carried, never computed**. |
| **Convergence vs. Exactness** | Starts with `AXIOM`: `Ω ← 1 + 1/Ω` (`STEP_T`), iteratively converging `Ω → φ` before operators crystallize. | **Zero convergence loop.** Eliminates Newton/fixed-point iteration (`124 ops` → `\|k\| ops`), starting directly at `(1, 0)` or `(0, 1)`. | Removes the floating-point/division bootstrap (`INV(x) = 1/x`) entirely; `φᵏ = (F(k), F(k−1))` is exact from step 0. |
| **Instruction Set** | Abstract macros (`STEP_T`, `STEP_S`, `DUAL`, `SCALE_PHI`, `NORM`, `CLOCK`, `ROT_I`, `NULL_GRID`) over a single `FIX` loop. | Concrete 348-byte x86-64 bare-metal [`phi_ring.asm`](./symbolic-machine/phi_ring.asm) (`add`, `sub`, `shl`, `shr`, `mov`, etc.; `.data: EMPTY`, `exit=161`). | Translates Cycle 4 (`SCALE_PHI`) and Cycle 5 (`NORM`/`CLOCK`) into real machine instructions with no `mul`, `div`, or FPU. |
| **Reversibility & Polarity** | Defines forward `STEP_T(x) = 1 + 1/x`, inverse `STEP_S(x) = 1/(x − 1)`, and conjugate `DUAL(x)` (`Ω ↔ Ψ`). | Implements forward `Ω·φ = (a+b, a)` and inverse `Ω/φ = (b, a−b)` via `ADD`/`SUB` only, expanding into [`hdgl_yin.hdgl`](./symbolic-machine3/hdgl_yin.hdgl) in `v3`. | Replaces division-based inverses (`1/(x − 1)`) with lossless integer subtraction (`(b, a−b)`). |
| **Mathematical Boundaries** | Treats Cycle 6 (`ROT_I`, `NULL_GRID`) as a universal signal/wave synthesizer inside the loop. | Explicitly defines **"The Honest Floor"**: maps split primes (`p ≡ ±1 mod 5`) as ring-native, inert primes (`p ≡ ±2 mod 5`) as imports, and `√φ` as the `FIRE` exit (`D² > φ`) in [`fire.py`](./symbolic-machine/fire.py). | Adds number-theoretic rigor (Cassini norm, Chebotarev split/inert classification, and integer threshold testing). |

### The Core Evolution: From "Converging on `φ`" to "Living Inside `ℤ[φ]`"

* **Closing the Bootstrap Loophole:** In [Post #17](https://zchg.org/t/hdgl-expressed-as-one-glyph/1039/17), Cycle 1 still relies on `INV(x) = 1 / x` and `STEP_T` converging `Ω → φ`, which in physical hardware still requires division or floating-point approximation. `Symbolic-Machine` solves this by recognizing that `SCALE_PHI` from Cycle 4 (`(a, b) → (a + b, a)`) doesn't need to wait for `Ω` to converge—it **is** the entire engine.
* **Turning Macros into Multi-Track Artifacts:** The six cycles sketched inside the single-file pseudo-assembly of Post #17 are modularized in the repo across [`phi_ring.asm`](./symbolic-machine/phi_ring.asm) (the 348-byte Cycle 4/5 kernel), [`fire.py`](./symbolic-machine/fire.py) (the `√φ` ring-exit boundary), [`hdgl_yin.hdgl`](./symbolic-machine3/hdgl_yin.hdgl) (Cycle 2/3 dual inversion), and [`co-emmerge - tock`](./co-emmerge%20-%20tock) (Cycle 5 parity clock & co-emergent state sync).


## Genesis & Theoretical Lineage

This substrate is the exact integer realization of the 6-cycle operator emergence blueprint originally published in [**HDGL Expressed as One Glyph** (Post #17)](https://zchg.org/t/hdgl-expressed-as-one-glyph/1039/17).

Where the initial single-register macro model (`Ω rq 1`) bootstrapped φ iteratively via division (`STEP_T(x) = 1 + 1/x`), `Symbolic-Machine` closes the bootstrap loophole by lifting Cycle 4's ring shift directly to step zero—carrying `(a, b) ≡ a·φ + b` as exact integers so division, convergence loops, and floating-point drift never enter the hardware.

| Post #17 Emergence Cycle | Blueprint Operator | `Symbolic-Machine` Realization |
| :--- | :--- | :--- |
| **Cycle 1–2:** Translation & Bijective Inverse | `STEP_T(x) = 1 + 1/x`, `STEP_S(x) = 1/(x − 1)` | Replaced division with pure `ADD`/`SUB` ring steps: `Ω·φ = (a+b, a)` and `Ω/φ = (b, a−b)` in `phi_ring.asm` & `ring.py`. |
| **Cycle 3:** Conjugate Dual | `DUAL(x)` (`Ω ↔ Ψ`, `ψ = 1 − φ = −1/φ`) | Expanded into dual-phase specification via `hdgl.hdgl` and `hdgl_yin.hdgl` (`symbolic-machine3`). |
| **Cycle 4:** Ring Shift-Add | `SCALE_PHI(a, b) → (a+b, a)` | Elevated to the core 348-byte bare-metal engine (`phi_ring.asm`, `.data` empty, `exit=161`). |
| **Cycle 5:** Parity & Norm Clock | `NORM(a, b) = b² + ab − a²`, `CLOCK(n) = (−1)ⁿ` | Formalized as Cassini trinary norm (`-1, 0, +1`) and co-emergent tick synchronization in `COEMERGENT.hdgl` & `spec_verify.py` (`co-emmerge - tock`). |
| **Cycle 6:** Harmonic & Ring Boundary | `ROT_I`, `NULL_GRID` | Bounded rigorously by **"The Honest Floor"** (split vs. inert primes `mod 5`) and the integer `FIRE` exit (`D² > φ`) in `fire.py` & `substrate.py`. |

# For Add-Only (no XOR) Security Considerations, Which MAY be Faster, and is about as Considerate of Security as one Man and his Bot Can Become without Peers to Bicker Amongst Themselves...
Consider https://github.com/stealthmachines/conscious , and consider it well!
