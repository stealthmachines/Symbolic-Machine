#!/usr/bin/env bash
# build phi_ring from source. needs nasm + ld.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
nasm -f elf64 phi_ring.asm -o /tmp/phi_ring.o
ld /tmp/phi_ring.o -o /tmp/phi_ring
echo "built: /tmp/phi_ring"
set +e; /tmp/phi_ring; echo "exit=$?  (expect 161 = floor(phi*100))"
