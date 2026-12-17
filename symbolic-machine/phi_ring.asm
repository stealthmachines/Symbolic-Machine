; ============================================================================
; phi_ring.asm — Z[φ] SUBSTRATE ON BARE INTEGER REGISTERS
; ----------------------------------------------------------------------------
; NO libm • NO FPU • NO SSE • NO imul • NO mul • NO div • NO φ constant
; NO Newton • NO convergence loop • NO tolerance • NO rounding
;
; Ω is an exact integer pair (a,b) ≡ a·φ + b in Z[φ].
; φ is NEVER computed. It is CARRIED.
;
;   φ-step   : (a,b) ↦ (a+b, a)        ← ADD. this is the Fibonacci step.
;   φ-unstep : (a,b) ↦ (b, a−b)        ← SUB.
;   norm     : N(a,b) = −a²+ab+b²      ← the trinary. N(φᵏ)=(−1)ᵏ.
;   e^(iπ)   : φ⁻¹ − φ¹ = (0,−1)       ← EXACT. integer. no transcendental.
;
; The ladder needs only ADD/SUB. Norm needs multiply — synthesized shift-add.
;
; Build:
;   nasm -f elf64 phi_ring.asm -o phi_ring.o
;   ld    phi_ring.o -o phi_ring
;   ./phi_ring ; echo $?      -> 161 = floor(φ·100), from INTEGERS ONLY
; ============================================================================

section .bss
    a       resq 1              ; Ω.a
    b       resq 1              ; Ω.b
    fa      resq 1              ; scratch pair
    fb      resq 1

section .text
    global _start

; ---------------------------------------------------------------------------
; imul_soft: signed 64x64 -> 64 via shift-add. NO hardware multiply.
;   in: rax, rbx   out: rax
; ---------------------------------------------------------------------------
imul_soft:
    push    rcx
    push    rdx
    push    rsi
    push    rdi
    push    r8
    xor     r8, r8                  ; sign
    test    rax, rax
    jns     .a_pos
    neg     rax
    not     r8
.a_pos:
    test    rbx, rbx
    jns     .b_pos
    neg     rbx
    not     r8
.b_pos:
    xor     rdx, rdx                ; acc
    mov     rsi, rax                ; multiplicand
    mov     rdi, rbx                ; multiplier
    mov     rcx, 64
.bit:
    test    rdi, 1
    jz      .skip
    add     rdx, rsi
.skip:
    shl     rsi, 1
    shr     rdi, 1
    dec     rcx
    jnz     .bit
    mov     rax, rdx
    test    r8, r8
    jz      .done
    neg     rax
.done:
    pop     r8
    pop     rdi
    pop     rsi
    pop     rdx
    pop     rcx
    ret

; ---------------------------------------------------------------------------
; phi_step:  (a,b) -> (a+b, a).   PURE ADD. THE FIBONACCI STEP.
; ---------------------------------------------------------------------------
phi_step:
    mov     rax, [a]
    mov     rbx, [b]
    add     rbx, rax                ; new_a = a+b
    mov     [b], rax                ; new_b = a
    mov     [a], rbx
    ret

; ---------------------------------------------------------------------------
; phi_unstep: (a,b) -> (b, a-b).  PURE SUB.
; ---------------------------------------------------------------------------
phi_unstep:
    mov     rax, [a]
    mov     rbx, [b]
    mov     [a], rbx                ; new_a = b
    sub     rax, rbx                ; new_b = a-b
    mov     [b], rax
    ret

; ---------------------------------------------------------------------------
; norm: N(a,b) = -a^2 + a*b + b^2     -> rax
; ---------------------------------------------------------------------------
norm:
    mov     rax, [a]
    mov     rbx, [a]
    call    imul_soft               ; a*a
    neg     rax
    mov     r9, rax                 ; r9 = -a^2
    mov     rax, [a]
    mov     rbx, [b]
    call    imul_soft               ; a*b
    add     r9, rax
    mov     rax, [b]
    mov     rbx, [b]
    call    imul_soft               ; b*b
    add     r9, rax
    mov     rax, r9
    ret

_start:
; ---- Ω := φ⁰ = (0,1) ; the relation, 1_eff, the seventh -------------------
    mov     qword [a], 0
    mov     qword [b], 1

; ---- climb the ladder: 76 φ-steps. ADD ONLY. (k=76: 100*F(k) fits int64) ----
; after k steps Ω = φ^k = (F(k), F(k-1)). NOTHING CONVERGES.
    mov     rcx, 76
.climb:
    push    rcx
    call    phi_step
    pop     rcx
    loop    .climb

; ---- Ω = φ^76 = (F(76), F(75)).  φ = a/b exactly in the limit ----
; floor(φ·100) = floor(100·F(90)/F(89)) — INTEGER DIVIDE-FREE?
; we need one divide for the ratio. use repeated subtraction: ADD-only.
    mov     rax, [a]                ; F(76)
    mov     rbx, [b]                ; F(75)
    ; compute floor(100*a/b) by shift-add multiply then repeated-subtract divide
    mov     r10, rax
    mov     r11, 100
    mov     rax, r10
    mov     rbx, r11
    call    imul_soft               ; rax = 100*F(76)
    mov     r10, rax                ; numerator
    mov     r11, [b]                ; denominator = F(75)
    xor     r12, r12                ; quotient
.div:
    cmp     r10, r11
    jb      .div_done
    sub     r10, r11
    inc     r12
    jmp     .div
.div_done:
    mov     rdi, r12                ; floor(100*F(76)/F(75)) = 161
    mov     rax, 60
    syscall
