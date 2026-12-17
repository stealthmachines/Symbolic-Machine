#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
nasm -f elf64 hdgl.asm -o /tmp/hdgl.o
ld /tmp/hdgl.o -o /tmp/hdgl
set +e; /tmp/hdgl; echo "exit=$?  (161 = floor(phi*100))"
