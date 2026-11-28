# Nand2Tetris Capstone Project — Make the Computer Draw a Box

**University:** K.R. Mangalam University  
**Course:** Nand to Tetris – I (ETCCNT301)  
**Roll Number:** 2501010170  
**Personal Number K:** 70  

---

## Project Overview

This capstone project implements the complete **Hack computer** from scratch:

1. **Part A** – Three HDL chips: `CPU.hdl`, `Memory.hdl`, `Computer.hdl`  
2. **Part B** – A full two-pass Python Hack assembler with line-number error reporting  
3. **Part C** – `Box.asm`, a Hack assembly program that draws a 48×20-pixel black rectangle starting at screen row 70, toggled by any keyboard key

---

## Folder Structure

```
capstone/
├── README.md
├── HDL/
│   ├── CPU.hdl          Hack CPU (ALU + registers + PC + decoder)
│   ├── Memory.hdl       Hack memory (RAM16K + Screen + Keyboard)
│   └── Computer.hdl     Top-level chip (CPU + Memory + ROM32K)
├── assembler/
│   ├── assembler.py     Two-pass Python Hack assembler
│   └── symbols.txt      Predefined symbol table reference
├── programs/
│   ├── Box.asm          Main capstone program (draws box on key press)
│   ├── Box.hack         Machine code for Box.asm (assembled by my assembler)
│   ├── Add.asm          Test: 2 + 3
│   ├── Add.hack
│   ├── Max.asm          Test: max(R0, R1)
│   ├── Max.hack
│   ├── Rect.asm         Test: draw rectangle
│   └── Rect.hack
├── tests/
│   └── test_results.md  Assembler and HDL test results
└── report/
    ├── Capstone_Report.md   University submission report
    └── Viva_Preparation.md  25+ viva Q&A
```

---

## Software Requirements

| Software | Version | Purpose |
|----------|---------|---------|
| Python | 3.8+ | Run the assembler |
| Nand2Tetris Hardware Simulator | 2.6+ | Test HDL chips |
| Nand2Tetris CPU Emulator | 2.6+ | Run Box.hack visually |

Download the Nand2Tetris suite from: https://www.nand2tetris.org/software

---

## How to Run the Python Assembler

```bash
# Navigate to the capstone directory
cd capstone

# Assemble Box.asm -> Box.hack
python3 assembler/assembler.py programs/Box.asm programs/Box.hack

# Assemble with auto-output filename (Add.asm -> Add.hack)
python3 assembler/assembler.py programs/Add.asm

# Assemble all programs
python3 assembler/assembler.py programs/Add.asm  programs/Add.hack
python3 assembler/assembler.py programs/Max.asm  programs/Max.hack
python3 assembler/assembler.py programs/Rect.asm programs/Rect.hack
python3 assembler/assembler.py programs/Box.asm  programs/Box.hack
```

Expected output:
```
Assembly successful: 76 instructions -> programs/Box.hack
```

---

## Assembler Error Reporting (K mod 3 = 1 Feature)

My K = 70. Since K mod 3 = **1**, the assembler reports detailed errors with original source line numbers.

**Example — invalid assembly file:**
```
@2
D=A
INVALID_INSTRUCTION_HERE
@5
XYZ=Q;FOO
```

**Output:**
```
Assembly FAILED for: bad.asm
Found 2 error(s):

  Line 3: invalid computation 'INVALID_INSTRUCTION_HERE'
  Line 5: invalid destination 'XYZ'
```

The assembler returns exit code **1** on failure. No Python tracebacks. No silent incorrect output.

---

## How to Run HDL Tests

> **Prerequisite:** Install Nand2Tetris software and locate the `projects/05/` folder.

1. Open the **Hardware Simulator**
2. Load `HDL/CPU.hdl`
3. Open `projects/05/CPU.tst` from the official suite
4. Click **Run** → All rows should show no comparison failures

Repeat for:
- `Memory.hdl` with `Memory.tst`
- `Computer.hdl` with `ComputerAdd.tst`, `ComputerMax.tst`, `ComputerRect.tst`

---

## How to Run Box.hack in CPU Emulator

1. Open the **CPU Emulator**
2. File → Load Program → select `programs/Box.hack`
3. Set **Animate: No Animation** (for speed)
4. Click **Run**
5. Scroll the Screen panel to row 70 (y=70)

**Without a key pressed:** Rows 70–89 remain white (pixels = 0).  
**While pressing any key:** A solid black rectangle 48 pixels wide × 20 rows tall appears.  
**After releasing the key:** The rectangle disappears.

---

## Box Dimensions and Memory Details

| Property | Value |
|----------|-------|
| K | 70 |
| Starting row | 70 |
| Height | 20 rows |
| Width | 48 pixels (3 × 16) |
| Horizontal position | 0 (left edge) |
| Screen base address | 16384 |
| Box start address | 16384 + (32 × 70) = **18624** |
| Words filled per row | 3 (addresses: addr, addr+1, addr+2) |
| Total word-fills | 60 (3 words × 20 rows) |

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `python3: command not found` | Install Python 3 from python.org |
| `FileNotFoundError` | Check you are in the `capstone/` directory |
| Assembler shows "invalid computation" | Check for typos in C-instruction fields |
| Box appears at wrong position | Verify `@18624` in Box.asm (= 16384 + 32×70) |
| HDL test file not found | Copy test scripts from official nand2tetris/projects/05/ folder |
| CPU Emulator not found | Download from nand2tetris.org/software |
