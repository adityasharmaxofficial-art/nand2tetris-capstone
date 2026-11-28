#!/usr/bin/env python3
"""
assembler.py  –  Hack Assembly Language Assembler
K.R. Mangalam University | ETCCNT301 | Roll: 2501010170
Personal Number K = 70  |  K mod 3 = 1

Extra Feature (K mod 3 = 1):
    For every invalid assembly instruction, print a clear error message
    containing its ORIGINAL source line number instead of crashing.
    Example:  "Line 7: invalid instruction"

Usage:
    python assembler.py input.asm [output.hack]
    If output filename is omitted, it is derived from input (e.g. Add.asm -> Add.hack)
"""

import sys
import os
import re

# ---------------------------------------------------------------------------
# Predefined symbols
# ---------------------------------------------------------------------------
PREDEFINED_SYMBOLS = {
    "SP"    : 0,
    "LCL"   : 1,
    "ARG"   : 2,
    "THIS"  : 3,
    "THAT"  : 4,
    "SCREEN": 16384,
    "KBD"   : 24576,
}
# R0 – R15
for _i in range(16):
    PREDEFINED_SYMBOLS[f"R{_i}"] = _i

# ---------------------------------------------------------------------------
# Computation codes  (a-bit + c1-c6)
# Format: "comp_mnemonic": "acccccc"
# ---------------------------------------------------------------------------
COMP_CODES = {
    # a=0
    "0"  : "0101010",
    "1"  : "0111111",
    "-1" : "0111010",
    "D"  : "0001100",
    "A"  : "0110000",
    "!D" : "0001101",
    "!A" : "0110001",
    "-D" : "0001111",
    "-A" : "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "D|A": "0010101",
    # a=1  (uses M instead of A)
    "M"  : "1110000",
    "!M" : "1110001",
    "-M" : "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "D|M": "1010101",
}

# ---------------------------------------------------------------------------
# Destination codes  (d1 d2 d3)
# ---------------------------------------------------------------------------
DEST_CODES = {
    ""   : "000",
    "M"  : "001",
    "D"  : "010",
    "MD" : "011",
    "DM" : "011",
    "A"  : "100",
    "AM" : "101",
    "MA" : "101",
    "AD" : "110",
    "DA" : "110",
    "AMD": "111",
    "ADM": "111",
    "DAM": "111",
    "DMA": "111",
    "MAD": "111",
    "MDA": "111",
}

# ---------------------------------------------------------------------------
# Jump codes  (j1 j2 j3)
# ---------------------------------------------------------------------------
JUMP_CODES = {
    ""   : "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111",
}

# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------
VALID_SYMBOL_RE = re.compile(r'^[A-Za-z_.$:][A-Za-z0-9_.$:]*$')

def is_valid_symbol(name: str) -> bool:
    return bool(VALID_SYMBOL_RE.match(name))


# ---------------------------------------------------------------------------
# PASS 1 – Strip and discover labels
# ---------------------------------------------------------------------------
def pass1(source_lines: list[str]) -> tuple[list[tuple[int, str]], dict[str, int]]:
    """
    Returns:
        clean_lines : list of (original_line_number, clean_instruction_text)
        symbol_table: dict mapping label/symbol names to ROM addresses
    """
    symbol_table = dict(PREDEFINED_SYMBOLS)
    clean_lines: list[tuple[int, str]] = []
    rom_address = 0
    errors: list[str] = []

    for orig_lineno, raw in enumerate(source_lines, start=1):
        # Remove inline comments
        line = raw.split("//")[0].strip()
        if not line:
            continue  # skip blank lines and pure comment lines

        if line.startswith("("):
            # Label declaration
            if line.endswith(")"):
                label = line[1:-1].strip()
                if not is_valid_symbol(label):
                    errors.append(f"Line {orig_lineno}: invalid label name '{label}'")
                elif label in symbol_table and symbol_table[label] != rom_address:
                    errors.append(
                        f"Line {orig_lineno}: duplicate label '{label}' "
                        f"(previously defined at ROM address {symbol_table[label]})"
                    )
                else:
                    symbol_table[label] = rom_address
                # Labels do NOT increment rom_address
            else:
                errors.append(f"Line {orig_lineno}: malformed label – missing closing ')'")
        else:
            clean_lines.append((orig_lineno, line))
            rom_address += 1

    return clean_lines, symbol_table, errors


# ---------------------------------------------------------------------------
# Translate A-instruction
# ---------------------------------------------------------------------------
def translate_a(value_str: str, orig_lineno: int) -> tuple[str | None, str | None]:
    """
    Returns (binary_string, error_message).
    Exactly one of the two will be None.
    """
    if value_str.lstrip("-").isdigit():
        value = int(value_str)
        if value < 0 or value > 32767:
            return None, f"Line {orig_lineno}: A-instruction value {value} out of range (0-32767)"
        return format(value, '016b'), None
    else:
        return None, f"Line {orig_lineno}: unresolved symbol '{value_str}' in A-instruction"


# ---------------------------------------------------------------------------
# Translate C-instruction
# ---------------------------------------------------------------------------
def translate_c(text: str, orig_lineno: int) -> tuple[str | None, str | None]:
    """
    Parse  [dest=]comp[;jump]  and return 16-bit binary or an error.
    """
    dest_str = ""
    jump_str = ""
    comp_str = text

    # Split on '=' for destination
    if "=" in comp_str:
        parts = comp_str.split("=", 1)
        dest_str = parts[0].strip().upper()
        comp_str = parts[1].strip()

    # Split on ';' for jump
    if ";" in comp_str:
        parts = comp_str.split(";", 1)
        comp_str = parts[0].strip()
        jump_str = parts[1].strip().upper()

    comp_str = comp_str.upper()

    # Validate
    if dest_str not in DEST_CODES:
        return None, f"Line {orig_lineno}: invalid destination '{dest_str}'"
    if comp_str not in COMP_CODES:
        return None, f"Line {orig_lineno}: invalid computation '{comp_str}'"
    if jump_str not in JUMP_CODES:
        return None, f"Line {orig_lineno}: invalid jump condition '{jump_str}'"

    bits = "111" + COMP_CODES[comp_str] + DEST_CODES[dest_str] + JUMP_CODES[jump_str]
    return bits, None


# ---------------------------------------------------------------------------
# PASS 2 – Translate instructions
# ---------------------------------------------------------------------------
def pass2(
    clean_lines: list[tuple[int, str]],
    symbol_table: dict[str, int],
) -> tuple[list[str], list[str]]:
    """
    Returns:
        machine_code : list of 16-bit binary strings
        errors       : list of error messages
    """
    machine_code: list[str] = []
    errors: list[str] = []
    next_var_address = 16  # new variables start at RAM[16]

    for orig_lineno, text in clean_lines:
        if text.startswith("@"):
            # A-instruction
            value_str = text[1:]
            if not value_str:
                errors.append(f"Line {orig_lineno}: empty A-instruction '@'")
                continue

            if value_str.isdigit():
                # Numeric literal
                bits, err = translate_a(value_str, orig_lineno)
            elif is_valid_symbol(value_str):
                # Symbol: resolve or allocate
                if value_str not in symbol_table:
                    symbol_table[value_str] = next_var_address
                    next_var_address += 1
                val = symbol_table[value_str]
                bits, err = translate_a(str(val), orig_lineno)
            else:
                bits, err = None, f"Line {orig_lineno}: invalid symbol '{value_str}' in A-instruction"

            if err:
                errors.append(err)
            else:
                machine_code.append(bits)

        elif text.startswith("("):
            # Orphan label that slipped through – should not happen, but guard
            errors.append(f"Line {orig_lineno}: unexpected label declaration in pass 2")

        else:
            # C-instruction
            bits, err = translate_c(text, orig_lineno)
            if err:
                errors.append(err)
            else:
                machine_code.append(bits)

    return machine_code, errors


# ---------------------------------------------------------------------------
# Main assembler entry point
# ---------------------------------------------------------------------------
def assemble(input_path: str, output_path: str) -> bool:
    """
    Read input_path, assemble to output_path.
    Returns True on success, False if there were assembly errors.
    """
    try:
        with open(input_path, "r", encoding="utf-8", errors="replace") as f:
            source_lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        return False
    except OSError as exc:
        print(f"Error reading {input_path}: {exc}", file=sys.stderr)
        return False

    # Pass 1
    clean_lines, symbol_table, p1_errors = pass1(source_lines)

    # Pass 2
    machine_code, p2_errors = pass2(clean_lines, symbol_table)

    all_errors = p1_errors + p2_errors

    # Report errors  (K mod 3 = 1 feature: line-number-based reporting)
    if all_errors:
        print(f"\nAssembly FAILED for: {input_path}", file=sys.stderr)
        print(f"Found {len(all_errors)} error(s):\n", file=sys.stderr)
        for msg in all_errors:
            print(f"  {msg}", file=sys.stderr)
        print("", file=sys.stderr)
        return False

    # Write output
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            for bits in machine_code:
                f.write(bits + "\n")
    except OSError as exc:
        print(f"Error writing {output_path}: {exc}", file=sys.stderr)
        return False

    print(f"Assembly successful: {len(machine_code)} instructions -> {output_path}")
    return True


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main():
    if len(sys.argv) < 2:
        print("Usage: python assembler.py input.asm [output.hack]", file=sys.stderr)
        print("       python assembler.py input.asm", file=sys.stderr)
        sys.exit(1)

    input_path = sys.argv[1]

    if len(sys.argv) >= 3:
        output_path = sys.argv[2]
    else:
        base = os.path.splitext(input_path)[0]
        output_path = base + ".hack"

    success = assemble(input_path, output_path)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
