// Rect.asm  –  Draws a filled rectangle at the top-left of the screen.
// RAM[0] rows tall, 16 pixels (1 word) wide.
// Standard Nand2Tetris Project 06 test program.

@R0
D=M
@INFINITE_LOOP
D;JLE        // if R0 <= 0 goto INFINITE_LOOP

(LOOP_INIT)
@counter
M=D          // counter = R0
@SCREEN
D=A
@address
M=D          // address = SCREEN (16384)

(LOOP)
@address
A=M
M=-1         // RAM[address] = -1 (all 16 pixels black)
@address
D=M
@32
D=D+A
@address
M=D          // address += 32  (next row)
@counter
MD=M-1       // counter--
@LOOP
D;JGT        // if counter > 0 goto LOOP

(INFINITE_LOOP)
@INFINITE_LOOP
0;JMP
