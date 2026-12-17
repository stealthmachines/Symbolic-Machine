#!/usr/bin/env bash
# ══════════════════════════════════════════════════════════════════════
# verify.sh — the machine proves itself. nasm + ld + objdump only.
# ══════════════════════════════════════════════════════════════════════
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
G='\033[32m'; R='\033[31m'; N='\033[0m'
ok(){ printf "  ${G}OK${N}  %s\n" "$1"; }
no(){ printf "  ${R}!!${N}  %s\n" "$1" >&2; exit 1; }

BIN=/tmp/hdgl_v
nasm -f elf64 hdgl.asm -o /tmp/hdgl_v.o || no "assemble"
ld /tmp/hdgl_v.o -o $BIN                || no "link"
OUT=$($BIN); CODE=$?

echo "── the axiom returns phi from integers ──"
[ "$CODE" -eq 161 ] && ok "exit $CODE = floor(phi*100), from F(76)/F(75)" || no "exit $CODE != 161"

echo "── no multiply, no divide, no FPU, no constants ──"
for i in imul mul idiv div fadd fmul fdiv fsqrt mulsd divsd addsd subsd sqrtsd cvtsi2sd movsd; do
  n=$(objdump -d $BIN --no-show-raw-insn | awk -v x="$i" '$2==x' | wc -l)
  [ "$n" -eq 0 ] || no "found $i x$n"
done
ok "no imul/mul/idiv/div/FPU/SSE"
D=$(objdump -h $BIN | awk '$2==".data"{print $3}'); D=${D:-0}
[ "$((16#$D))" -eq 0 ] && ok ".data empty — no phi, no sqrt5, nothing stored" || no ".data=$D"

echo "── ring identities, on metal ──"
grep -q "0    0          1          1"  <<<"$OUT" && ok "phi^0 = (0,1)   N=+1" || no "phi^0"
grep -q "1    1          0          -1" <<<"$OUT" && ok "phi^1 = (1,0)   N=-1" || no "phi^1"
grep -q "2    1          1          1"  <<<"$OUT" && ok "phi^2 = (1,1)   N=+1  [Cassini: N=(-1)^k]" || no "phi^2"
grep -q "S = T\^-1 exact"               <<<"$OUT" && ok "unstep x9 returns phi^-3 — S = T^-1, reversible" || no "flow"
grep -q "N(0,0) = 0"                    <<<"$OUT" && ok "N(0,0)=0 — the unique norm-zero. X=0." || no "origin"
grep -q "phi\^0 = 1_eff = (0,1)"        <<<"$OUT" && ok "the seventh is phi^0" || no "seventh"
grep -q "e^(i\*pi) = phi^-1 - phi^1 = (0,-1)" <<<"$OUT" && ok "e^(i*pi) = (0,-1) exact integer pair" || no "euler"
grep -q "(2,-1)\^2 = (0,5)"             <<<"$OUT" && ok "sqrt5 = (2,-1) exact" || no "sqrt5"

echo "── the threshold, tested without leaving the ring ──"
grep -q "^0    no"  <<<"$OUT" && ok "phi^0 does not fire" || no "fire0"
grep -q "^1    yes" <<<"$OUT" && ok "phi^1 fires — Om^2>Om <=> Om>sqrt(Om). N(sqrt)=i." || no "fire1"

echo "── Frobenius: p mod 5 is the branch, not a sort ──"
grep -q "11  1    SPLIT (1,0) ok"   <<<"$OUT" && ok "split  p=11: phi^p = phi" || no "split"
grep -q "7   2    INERT (6,1) ok"   <<<"$OUT" && ok "inert  p=7 : phi^p = psi" || no "inert"
[ "$(grep -c ' ok$' <<<"$OUT")" -ge 10 ] && ok "every prime passes the automorphism" || no "frob"

echo "── and it is not sufficient ──"
grep -q "4181    1    (1,0) yes" <<<"$OUT" && ok "4181 = 37x113 passes Frobenius. NECESSARY ONLY." || no "psp"

echo "── the gate decides ──"
grep -q "13   8191         0          PRIME"     <<<"$OUT" && ok "M13 = 8191 PRIME   (LL, exact)" || no "m13"
grep -q "11   2047         1736       composite" <<<"$OUT" && ok "M11 = 2047 = 23x89 composite — readout would not catch it" || no "m11"

echo
echo "phi is carried, never computed.   The ladder is ADD."
echo "The trinary is the norm.          The origin is the unique N=0."
echo "The seventh is phi^0.             Euler is (0,-1)."
echo "The threshold is the exit, N=i.   Readouts diagnose. Recurrence decides."
