# Test Results
## K.R. Mangalam University | ETCCNT301 | Roll: 2501010170

---

## 1. Python Assembler Tests

All tests executed on: 2026-11-28  
Python version: 3.13.7

| Test Case | Input File | Expected Outcome | Actual Outcome | Status |
|-----------|-----------|-----------------|----------------|--------|
| Add.asm assembles | Add.asm | 6-line .hack file | 6 instructions generated | **PASS** |
| Max.asm assembles | Max.asm | 16-line .hack file | 16 instructions generated | **PASS** |
| Rect.asm assembles | Rect.asm | 25-line .hack file | 25 instructions generated | **PASS** |
| Box.asm assembles | Box.asm | 76-line .hack file | 76 instructions generated | **PASS** |
| Error line numbers (K mod 3=1) | bad_test.asm | Line N: error messages | "Line 3: invalid computation", "Line 5: invalid destination" | **PASS** |
| Duplicate label detection | dup_test.asm | Error: duplicate label | "duplicate label 'LOOP'" error | **PASS** |
| Non-zero exit on error | bad_test.asm | exit code 1 | exit code 1 | **PASS** |
| Auto output filename | Add.asm (no arg 2) | Add.hack created | Add.hack created | **PASS** |

### Add.hack Correctness Verification

Add.hack output compared against known Nand2Tetris reference values:

```
Reference       Generated       Match?
0000000000000010  0000000000000010  ✓  (@2)
1110110000010000  1110110000010000  ✓  (D=A)
0000000000000011  0000000000000011  ✓  (@3)
1110000010010000  1110000010010000  ✓  (D=D+A)
0000000000000010  0000000000000010  ✓  (@2)
1110001100001000  1110001100001000  ✓  (M=D)
```

**Result: EXACT MATCH with official reference ✓**

---

## 2. Box.asm Dimension Verification

| Parameter | Expected | Computed |
|-----------|----------|----------|
| K | 70 | 70 |
| Starting row | 70 | 70 |
| Height | 20 rows | 20 rows |
| Width | 48 pixels | 3 words × 16 px = 48 px ✓ |
| Starting address | 18624 | 16384 + 32×70 = 18624 ✓ |
| Words per row | 3 | 3 ✓ |
| Total word writes | 60 | 20 rows × 3 words = 60 ✓ |

---

## 3. HDL Tests

The Nand2Tetris Hardware Simulator is a Java application (HardwareSimulator.sh / .bat).  
It was **not found** in this workspace.

**Action required:** You must run the following tests manually using the Nand2Tetris Hardware Simulator:

| Test Script | Chip | Expected Result |
|-------------|------|-----------------|
| CPU.tst | CPU.hdl | All compare lines pass |
| Memory.tst | Memory.hdl | All compare lines pass |
| ComputerAdd.tst | Computer.hdl + Add.hack | RAM[2] = 5 after 6 steps |
| ComputerMax.tst | Computer.hdl + Max.hack | RAM[2] = max(RAM[0],RAM[1]) |
| ComputerRect.tst | Computer.hdl + Rect.hack | Screen rows 0–(R0-1) filled |

### How to Run HDL Tests Manually

1. Download Nand2Tetris software from https://www.nand2tetris.org/software
2. Open the **Hardware Simulator** (HardwareSimulator.sh on Mac/Linux)
3. Load `HDL/CPU.hdl`
4. Load `tests/CPU.tst` from the official test suite (found in nand2tetris/projects/05/)
5. Click **Run** — all comparisons should show green

> **Screenshot Placeholder:** [Insert screenshot of CPU test passing here]

---

## 4. CPU Emulator Tests for Box.asm

The Nand2Tetris CPU Emulator is required to visually verify Box.asm.

| Test | Procedure | Expected |
|------|-----------|----------|
| TEST 1: No key | Load Box.hack; run; do not press any key | Screen area rows 70–89 is white |
| TEST 2: Key pressed | Press any key while running | Black 48×20 pixel rectangle appears at row 70 |
| TEST 3: Key released | Release key | Rectangle disappears; screen white again |
| TEST 4: Dimensions | Inspect screen memory 18624–18626 | Words = 0xFFFF when key held |

> **Screenshot Placeholder:** [Insert CPU Emulator screenshot showing black box here]

---

## 5. Error Reporting Feature Demonstration (K mod 3 = 1)

Tested with a file containing two invalid lines:

**Input (bad_test.asm):**
```
@2
D=A
INVALID_INSTRUCTION_HERE
@5
XYZ=Q;FOO
```

**Output:**
```
Assembly FAILED for: bad_test.asm
Found 2 error(s):

  Line 3: invalid computation 'INVALID_INSTRUCTION_HERE'
  Line 5: invalid destination 'XYZ'
```

**Exit code:** 1  
**Result: PASS ✓**

---

## 6. Pong.asm

Pong.asm is a large program (> 20,000 lines of assembly) provided by the official Nand2Tetris course.  
It was not included in the workspace and cannot be tested without the official file.

**Status: NOT TESTED — file not available in workspace**  
To test: Copy Pong.asm from nand2tetris/projects/06/pong/ and run:  
`python3 assembler/assembler.py programs/Pong.asm programs/Pong.hack`
