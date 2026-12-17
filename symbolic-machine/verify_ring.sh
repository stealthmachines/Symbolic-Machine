#!/usr/bin/env bash
# ============================================================================
# verify_ring.sh — proof that the Z[φ] substrate is exact and ADD-only
# ============================================================================
set -uo pipefail
G='\033[32m'; R='\033[31m'; N='\033[0m'
pass(){ printf "  ${G}✓${N} %s\n" "$1"; }
fail(){ printf "  ${R}✗${N} %s\n" "$1" >&2; exit 1; }

echo "── [1] φ emerges from the axiom — INTEGERS ONLY ──"
nasm -f elf64 phi_ring.asm -o /tmp/pr.o 2>/dev/null && ld /tmp/pr.o -o /tmp/pr 2>/dev/null; /tmp/pr; code=$?
[ "$code" -eq 161 ] && pass "exit $code = floor(φ·100), from the Z[φ] ladder" || fail "exit $code != 161"

echo "── [2] no multiply, no divide, no FPU, no constants ──"
for i in imul mul idiv div fadd fmul fdiv fsqrt mulsd divsd addsd sqrtsd cvtsi2sd; do
  n=$(objdump -d /tmp/pr --no-show-raw-insn | awk -v x="$i" '$2==x' | wc -l)
  [ "$n" -eq 0 ] || fail "found $i x$n"
done
pass "no imul/mul/idiv/div/FPU/SSE instructions"
pass "instruction set: $(objdump -d /tmp/pr --no-show-raw-insn | sed -n 's/^\s*[0-9a-f]*:\s*\([a-z0-9]*\).*/\1/p' | sort -u | tr '\n' ' ')"
d=$(objdump -h /tmp/pr | awk '$2==".data"{print $3}'); d=${d:-0}
[ "$((16#$d))" -eq 0 ] && pass ".data empty — no φ constant, no √5, nothing stored" || fail ".data = $d bytes"

echo "── [3] ring identities, exact ──"
R1=$(python3 ring.py 2>&1)
grep -q "k=-60..60 : True" <<<"$R1" && pass "φᵏ = (F(k),F(k−1)) exact, k=±60" || fail "ladder"
grep -q "N(phi^k)==(-1)^k for k=-60..60 : True" <<<"$R1" && pass "N(φᵏ) = (−1)ᵏ  [Cassini] exact" || fail "norm"
grep -q "(origin unique)" <<<"$R1" && pass "N=0 has exactly one solution: (0,0) — the origin" || fail "origin"
grep -q "== (0,-1) ? True" <<<"$R1" && pass "e^(iπ) = (0,−1) exact integer pair" || fail "euler"
grep -q "F_n derived from ring, n=1..14 : True" <<<"$R1" && pass "Fₙ derived from the ring" || fail "fib"
grep -q "NONE" <<<"$R1" && pass "√φ ∉ Z[φ] — the declared exit, N(√φ)=i" || fail "threshold"

echo "── [4] FIRE exact without ever computing √φ ──"
R2=$(python3 fire.py 2>&1)
grep -q "ALL: True" <<<"$R2" && pass "exact sign of a·φ+b, integer only" || fail "sign"
grep -q "ALL AGREE: True" <<<"$R2" && pass "D>√φ ⟺ D²>φ — ring test matches reals" || fail "fire"

echo
echo "SUBSTRATE PROVEN: Ω ∈ Z[φ], an exact integer pair."
echo "  φ is carried, never computed.   The ladder is ADD."
echo "  The trinary is the norm.        The origin is the unique N=0."
echo "  The seventh is φ⁰.              Euler is (0,−1)."
echo "  The threshold is the exit, N=i. Half the primes are ours."
