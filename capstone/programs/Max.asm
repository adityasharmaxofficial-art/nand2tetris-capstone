// Max.asm  –  Computes RAM[2] = max(RAM[0], RAM[1])
// Standard Nand2Tetris Project 06 test program.

@R0
D=M          // D = RAM[0]
@R1
D=D-M        // D = RAM[0] - RAM[1]
@OUTPUT_FIRST
D;JGT        // if (RAM[0]-RAM[1]) > 0 goto OUTPUT_FIRST
@R1
D=M          // D = RAM[1]  (RAM[1] >= RAM[0])
@OUTPUT_D
0;JMP
(OUTPUT_FIRST)
@R0
D=M          // D = RAM[0]
(OUTPUT_D)
@R2
M=D          // RAM[2] = D
(INFINITE_LOOP)
@INFINITE_LOOP
0;JMP
