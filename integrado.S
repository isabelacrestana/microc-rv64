.option norelax
.text
.globl _start
_start:
call .Lfunction_1
addi sp, sp, -16
sd a0, 0(sp)
ld a0, 0(sp)
li a7, 93
ecall
.Lfunction_0:
li t3, 16
sub sp, sp, t3
sd s0, 0(sp)
sd ra, 8(sp)
lla a1, .Lstring_0
li a2, 7
call .Lwrite
lla a1, .Lstring_1
li a2, 1
call .Lwrite
li s0, 1
mv a0, s0
j .Lreturn_0
.Lreturn_0:
ld s0, 0(sp)
ld ra, 8(sp)
li t3, 16
add sp, sp, t3
ret
.Lfunction_1:
li t3, 32
sub sp, sp, t3
sd s0, 0(sp)
sd s1, 8(sp)
sd ra, 16(sp)
li s0, 0
mv s0, s0
.Llabel_1_0:
li s1, 3
blt s0, s1, .Llabel_1_1
j .Llabel_1_2
.Llabel_1_1:
slli s1, s0, 3
mv a0, s1
call .Linteger
lla a1, .Lstring_1
li a2, 1
call .Lwrite
addi s0, s0, 1
mv s0, s0
j .Llabel_1_0
.Llabel_1_2:
j .Llabel_1_4
.Llabel_1_3:
call .Lfunction_0
mv s1, a0
bne s1, zero, .Llabel_1_4
j .Llabel_1_5
.Llabel_1_4:
li s1, 1
j .Llabel_1_6
.Llabel_1_5:
li s1, 0
.Llabel_1_6:
mv s1, s1
mv a0, s1
call .Lboolean
lla a1, .Lstring_1
li a2, 1
call .Lwrite
mv a0, s0
j .Lreturn_1
.Lreturn_1:
ld s0, 0(sp)
ld s1, 8(sp)
ld ra, 16(sp)
li t3, 32
add sp, sp, t3
ret

.Lwrite:
 li a0, 1
 li a7, 64
 ecall
 ret
.Lboolean:
 beqz a0, .Lfalse
 lla a1, .Ltrue_text
 li a2, 4
 j .Lwrite
.Lfalse:
 lla a1, .Lfalse_text
 li a2, 5
 j .Lwrite
.Linteger:
 addi sp, sp, -32
 addi t0, sp, 32
 mv t1, a0
 li t4, 10
 slt t5, a0, zero
 beqz t5, .Ldigits
 neg t1, t1
.Ldigits:
 remu t2, t1, t4
 divu t1, t1, t4
 addi t2, t2, 48
 addi t0, t0, -1
 sb t2, 0(t0)
 bnez t1, .Ldigits
 beqz t5, .Lnumber_write
 addi t0, t0, -1
 li t2, 45
 sb t2, 0(t0)
.Lnumber_write:
 mv a1, t0
 addi a2, sp, 32
 sub a2, a2, t0
 li a0, 1
 li a7, 64
 ecall
 addi sp, sp, 32
 ret
.section .rodata
.Ltrue_text: .ascii "true"
.Lfalse_text: .ascii "false"
.section .rodata
.Lstring_0:
.byte 99,104,97,109,97,100,97
.Lstring_1:
.byte 10
