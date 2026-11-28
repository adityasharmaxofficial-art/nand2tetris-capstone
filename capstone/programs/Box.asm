// Box.asm  –  Draw a black rectangle when a key is pressed
// K.R. Mangalam University | ETCCNT301 | Roll: 2501010170
// Personal Number K = 70
//
// Box specifications (K = 70):
//   Starting row    = 70
//   Height          = 20 rows
//   Width           = 48 pixels = 3 screen words per row
//   Horizontal pos  = 0 (left edge of screen)
//
// Screen memory layout:
//   SCREEN base = 16384
//   Each row    = 32 words  (512 pixels / 16 pixels-per-word)
//   Row r start = 16384 + (32 * r)
//
// My box starts at:
//   16384 + (32 * 70) = 16384 + 2240 = 18624
//
// Each row: write 3 consecutive words (covering pixels 0-47)
// Total writes: 3 words × 20 rows = 60 write operations (via loop)
//
// Algorithm:
//   MAIN_LOOP:
//     read KBD
//     if KBD != 0 goto DRAW
//     goto ERASE
//   DRAW:    fill box words with -1 (0xFFFF = all pixels black)
//   ERASE:   fill box words with  0 (all pixels white)
//   goto MAIN_LOOP

// -----------------------------------------------------------------------
// Constants stored in variables (computed once at the top)
// -----------------------------------------------------------------------

// BOX_START = 16384 + 32*70 = 18624
// Store in variable 'boxstart'
@18624
D=A
@boxstart
M=D             // boxstart = 18624

// -----------------------------------------------------------------------
// MAIN_LOOP: continuously poll keyboard
// -----------------------------------------------------------------------
(MAIN_LOOP)
    @KBD
    D=M             // D = keyboard value
    @DRAW
    D;JNE           // if key pressed (D != 0) goto DRAW
    @ERASE
    0;JMP           // else goto ERASE

// -----------------------------------------------------------------------
// DRAW: fill 3 words × 20 rows with -1 (black)
// -----------------------------------------------------------------------
(DRAW)
    @boxstart
    D=M
    @addr
    M=D             // addr = boxstart (first word of row 70)
    @20
    D=A
    @rowcount
    M=D             // rowcount = 20

(DRAW_ROW_LOOP)
    // Word 0 of this row
    @addr
    A=M
    M=-1

    // Word 1 of this row
    @addr
    D=M
    @1
    A=D+A
    M=-1

    // Word 2 of this row
    @addr
    D=M
    @2
    A=D+A
    M=-1

    // Advance addr by 32 to next row
    @addr
    D=M
    @32
    D=D+A
    @addr
    M=D

    // Decrement row counter
    @rowcount
    MD=M-1
    @DRAW_ROW_LOOP
    D;JGT           // if rowcount > 0 loop

    @MAIN_LOOP
    0;JMP           // finished drawing, go back to polling

// -----------------------------------------------------------------------
// ERASE: fill 3 words × 20 rows with 0 (white)
// -----------------------------------------------------------------------
(ERASE)
    @boxstart
    D=M
    @addr
    M=D             // addr = boxstart
    @20
    D=A
    @rowcount
    M=D             // rowcount = 20

(ERASE_ROW_LOOP)
    // Word 0
    @addr
    A=M
    M=0

    // Word 1
    @addr
    D=M
    @1
    A=D+A
    M=0

    // Word 2
    @addr
    D=M
    @2
    A=D+A
    M=0

    // Next row
    @addr
    D=M
    @32
    D=D+A
    @addr
    M=D

    @rowcount
    MD=M-1
    @ERASE_ROW_LOOP
    D;JGT

    @MAIN_LOOP
    0;JMP
