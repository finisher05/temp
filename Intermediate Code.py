# Generate Intermediate code of a two-pass Assembler for the given source code.
"""
DETAILED EXPLANATION:
This code simulates Pass-1 of a Two-Pass Assembler with the primary goal of 
generating the Intermediate Code (IC).

The Intermediate Code is a machine-independent representation of the assembly program.
It converts mnemonic opcodes, registers, and operands into a standardized format:
- (IS, Code) : Imperative Statements (e.g., ADD, SUB, MOVER)
- (AD, Code) : Assembler Directives (e.g., START, END, LTORG)
- (DL, Code) : Declarative Statements (e.g., DS, DC)
- (RG, Code) : Registers (e.g., AREG -> 1, BREG -> 2)
- (C, Value) : Constant values
- (S, Index) : Symbol Table reference
- (L, Index) : Literal Table reference

This IC is then used by Pass-2 to easily generate the final machine code 
without having to re-parse the strings.

OUTPUT EXPLANATION:
- START 100           -> (AD, 01): Assembler Directive 01 (START), (C, 100): Constant 100
- L1 MOVER AREG, ='5' -> L1 is a label. (IS, 04): Imperative Statement 04 (MOVER), (1): Register AREG, (L, 0): Literal Table index 0
- ADD AREG, B         -> (IS, 01): Imperative Statement 01 (ADD), (1): Register AREG, (S, 1): Symbol Table index 1 (B)
- LTORG               -> (AD, 05): Assembler Directive 05 (LTORG)
- B DS 1              -> B is a label. (DL, 01): Declarative Statement 01 (DS), (C, 1): Constant 1
- L2 MOVER BREG, ='1' -> L2 is a label. (IS, 04): Imperative Statement 04 (MOVER), (2): Register BREG, (L, 1): Literal Table index 1
- ORIGIN L2           -> (AD, 03): Assembler Directive 03 (ORIGIN), (S, 2): Symbol Table index 2 (L2)
- C DC 1              -> C is a label. (DL, 02): Declarative Statement 02 (DC), (C, 1): Constant 1
- END                 -> (AD, 02): Assembler Directive 02 (END)
"""

def generate_intermediate_code():
    # Hardcoded assembly source code
    source_code = [
        "START 100",
        "L1 MOVER AREG, ='5'",
        "ADD AREG, B",
        "LTORG",
        "B DS 1",
        "L2 MOVER BREG, ='1'",
        "ORIGIN L2",
        "C DC 1",
        "END"
    ]

    # Mnemonic tables for Intermediate Code generation
    OPTAB = {
        "STOP":  ("IS", "00"), "ADD":   ("IS", "01"), "SUB":   ("IS", "02"),
        "MULT":  ("IS", "03"), "MOVER": ("IS", "04"), "MOVEM": ("IS", "05"),
        "COMP":  ("IS", "06"), "BC":    ("IS", "07"), "DIV":   ("IS", "08"),
        "READ":  ("IS", "09"), "PRINT": ("IS", "10"),
        "START": ("AD", "01"), "END":   ("AD", "02"), "ORIGIN":("AD", "03"),
        "EQU":   ("AD", "04"), "LTORG": ("AD", "05"),
        "DS":    ("DL", "01"), "DC":    ("DL", "02")
    }

    REGISTERS = {
        "AREG": "1",
        "BREG": "2",
        "CREG": "3",
        "DREG": "4"
    }

    symtab = {}       # Dictionary to store symbols and their assigned index
    littab = []       # List to store literals and their assigned index
    
    # Helper index trackers for Symbol Table
    sym_idx = 0
    
    print("--- Intermediate Code Generation ---")
    print(f"{'Source Statement':<25} {'Intermediate Code'}")
    print("-" * 55)

    # Process source code line by line
    for line in source_code:
        # Remove commas for easier string parsing and split by whitespace
        parts = line.replace(",", "").split()
        ic_line = []  # List to hold the intermediate code elements for the current line
        
        # --- 1. Check and process labels (Symbols) ---
        # If the first token isn't a known instruction from OPTAB, it must be a label
        if parts[0] not in OPTAB:
            label = parts[0]
            # Add to symbol table if it's the first time we see this label
            if label not in symtab:
                symtab[label] = sym_idx
                sym_idx += 1
            # Remove the label from the parts list so the rest of the line can be processed
            parts = parts[1:] 
            
        # If the line was just a label or empty, skip further processing
        if not parts:
            continue
            
        mnemonic = parts[0]
        
        # --- 2. Process Mnemonic (Instruction/Directive) ---
        # Look up the instruction in the OPTAB to get its class (IS, AD, DL) and machine code
        if mnemonic in OPTAB:
            ic_line.append(f"({OPTAB[mnemonic][0]}, {OPTAB[mnemonic][1]})")
            
        # --- 3. Process Operands ---
        # If there are elements after the mnemonic, they are operands (registers, literals, etc.)
        if len(parts) > 1:
            for operand in parts[1:]:
                
                # Check if operand is a known Register
                if operand in REGISTERS:
                    ic_line.append(f"({REGISTERS[operand]})")
                    
                # Check if operand is a Literal (e.g., ='5')
                elif operand.startswith("='") and operand.endswith("'"):
                    # Add to literal table if not already present
                    if operand not in littab:
                        littab.append(operand)
                    lit_index = littab.index(operand)
                    ic_line.append(f"(L, {lit_index})")
                    
                # Check if operand is a Constant (e.g., 100 in START 100)
                elif operand.isdigit():
                    ic_line.append(f"(C, {operand})")
                    
                # If it's none of the above, it must be a Symbol (e.g., B in ADD AREG, B)
                else: 
                    # If it's a forward reference (symbol not yet in symtab), add it
                    if operand not in symtab:
                        symtab[operand] = sym_idx
                        sym_idx += 1
                    symbol_index = symtab[operand]
                    ic_line.append(f"(S, {symbol_index})")

        # Print the original source code line and its corresponding IC side by side
        print(f"{line:<25} {' '.join(ic_line)}")

if __name__ == '__main__':
    generate_intermediate_code()