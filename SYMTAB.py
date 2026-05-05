# Generate Symbol table, Literal table, Pool table of a two-pass Assembler for the given source code.
"""
DETAILED EXPLANATION:
This code simulates Pass-1 of a Two-Pass Assembler. The main goals of Pass-1 are:
1. Assign memory addresses to instructions and data (using a Location Counter - LC).
2. Construct the Symbol Table (SYMTAB) to keep track of labels and their memory addresses.
3. Construct the Literal Table (LITTAB) to manage constants/literals and assign memory 
   addresses to them at appropriate directives (LTORG or END).
4. Construct the Pool Table (POOLTAB) to keep track of different literal pools.

Pass-2 would use these tables to generate the actual machine code.

OUTPUT EXPLANATION:
- SYMTAB (Symbol Table): Maps labels to their Location Counter (LC) values.
  - L1: 100 (Address of instruction "L1 MOVER AREG, ='5'")
  - B: 103 (Address where "B DS 1" is declared)
  - L2: 104 (Address of instruction "L2 MOVER BREG, ='1'")
  - C: 104 (LC reset to 104 by "ORIGIN L2", so "C DC 1" gets 104)

- LITTAB (Literal Table): Maps literals to assigned addresses when LTORG/END is hit.
  - ='5': 102 (Assigned at LTORG, LC after "ADD AREG, B")
  - ='1': 105 (Assigned at END, LC after "C DC 1" evaluates)

- POOLTAB (Pool Table): Tracks start indices of LITTAB for each pool.
  - Pool 0: Starts at LITTAB index 0 (contains ='5')
  - Pool 1: Starts at LITTAB index 1 (contains ='1')
"""

def generate_tables():
    # Hardcoded assembly source code. 
    # Usually, an assembler reads this line-by-line from a .asm or .txt file.
    source_code = [
        "START 100",             # Initializes Location Counter (LC) to 100
        "L1 MOVER AREG, ='5'",   # L1 becomes a symbol. ='5' is a literal added to LITTAB
        "ADD AREG, B",           # Forward reference for symbol B
        "LTORG",                 # Allocates memory to all unassigned literals processed so far
        "B DS 1",                # Symbol B is defined here. Allocates 1 memory space
        "L2 MOVER BREG, ='1'",   # L2 becomes a symbol. ='1' is a literal
        "ORIGIN L2",             # Changes LC to the address associated with symbol L2
        "C DC 1",                # Symbol C is defined here. Allocates 1 memory space for constant
        "END"                    # End of program. Allocates memory for remaining literals
    ]

    # Data Structures for Pass 1
    # SYMTAB stores labels as keys and their memory addresses as values.
    symtab = {}       # Layout: {symbol: address}
    
    # LITTAB stores a list of lists. Each entry is [literal_value, memory_address].
    littab = []       # Layout: [[literal, address]]
    
    # POOLTAB keeps track of literal pools. It stores the starting index in LITTAB 
    # for each pool. The first pool always starts at index 0.
    pooltab = [0]     
    
    lc = 0  # Location Counter: keeps track of the current memory address
    
    def process_literals(lc):
        """
        Assigns addresses to all literals in the current pool that do not have 
        an address yet (address == -1). 
        This is called when LTORG or END directives are encountered.
        """
        pool_start_index = pooltab[-1]
        for i in range(pool_start_index, len(littab)):
            if littab[i][1] == -1:  # Process only unassigned literals
                littab[i][1] = lc
                lc += 1             # Increment LC for each literal assigned
        return lc

    print("--- Hardcoded Source Code ---")
    for line in source_code:
        print(line)
        # Clean the line by removing commas and splitting by spaces to get individual tokens
        parts = line.replace(",", "").split()
        
        # --- Handle Assembler Directives and Pseudo-opcodes ---
        
        # START sets the initial Location Counter
        if "START" in parts:
            lc = int(parts[1])
            continue
            
        # LTORG allocates memory for the current pool of literals
        elif "LTORG" in parts:
            lc = process_literals(lc)
            # A new pool is created starting from the current size of the literal table
            pooltab.append(len(littab))
            continue
            
        # END allocates memory for the final pool of literals
        elif "END" in parts:
            lc = process_literals(lc)
            continue
            
        # ORIGIN modifies the Location Counter to point to an existing symbol's address
        elif "ORIGIN" in parts:
            if parts[1] in symtab:
                lc = symtab[parts[1]]
            continue
            
        # --- Handle Instructions and Declarations ---
        # List of expected opcodes/mnemonics. If the first word isn't here, it's a label.
        instruction_set = ["MOVER", "MOVEM", "ADD", "SUB", "MULT", "DIV", "BC", "COMP", "PRINT", "READ", "DS", "DC"]
        
        # If the first string token is not an instruction, it must be a label (Symbol)
        if parts[0] not in instruction_set:
            label = parts[0]
            # Add to symbol table with current Location Counter
            if label not in symtab:
                symtab[label] = lc
            
            # Check for declarative statements like DS (Declare Storage) or DC (Declare Constant)
            if "DS" in parts:
                lc += int(parts[-1])  # DS reserves multiple words of memory
                continue
            elif "DC" in parts:
                lc += 1               # DC reserves one constant word of memory
                continue
                
        # --- Handle Literals in Operands ---
        # Any operand starting with = is a literal, e.g., ='5'
        for part in parts:
            if part.startswith("='") and part.endswith("'"):
                # Append to literal table with a placeholder address of -1
                littab.append([part, -1])  
                
        # For standard instructions (MOVER, ADD, etc.), they take up 1 word in memory
        lc += 1
        
    # --- Output the generated Tables ---
    print("\n--- SYMBOL TABLE (SYMTAB) ---")
    print(f"{'Symbol':<10} {'Address':<10}")
    for sym, addr in symtab.items():
        print(f"{sym:<10} {addr:<10}")
        
    print("\n--- LITERAL TABLE (LITTAB) ---")
    print(f"{'Index':<10} {'Literal':<10} {'Address':<10}")
    for i, lit in enumerate(littab):
        addr = lit[1] if lit[1] != -1 else "Unassigned"
        print(f"{i:<10} {lit[0]:<10} {addr:<10}")
        
    print("\n--- POOL TABLE (POOLTAB) ---")
    print(f"{'Pool Num':<10} {'LITTAB Index (Start)':<20}")
    for i, p in enumerate(pooltab):
        if p < len(littab):  # Exclude trailing empty pool if any
            print(f"{i:<10} #{p:<10}")

if __name__ == '__main__':
    generate_tables()