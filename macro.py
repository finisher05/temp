# Assignment 2: Design suitable data structures & implement a two-pass Macro processor.
"""
DETAILED EXPLANATION:
This code implements a simple Two-Pass Macro Processor.
Macros allow programmers to define a block of code once and reuse it multiple times.

Pass-1 (Definition Processing):
- Scans the source code for macro definitions enclosed between "MACRO" and "MEND".
- Builds the Macro Name Table (MNT): Stores the macro name, number of parameters, and the starting index of its definition in the MDT.
- Builds the Macro Definition Table (MDT): Stores the actual lines of code inside the macro. 
  Formal parameters (like &X, &Y) are replaced by positional indicators (like #1, #2) to make substitution easier in Pass 2.
- Creates an Intermediate Source Code without the macro definitions.

Pass-2 (Macro Expansion):
- Reads the Intermediate Source Code line by line.
- Identifies macro calls by checking if a mnemonic exists in the MNT.
- When a macro call is found (e.g., INCR N1, N2), it maps the actual parameters (N1, N2) 
  to the positional indicators (#1, #2) setup in Pass 1.
- Replaces the macro call line with the fully expanded template blocks extracted from the MDT.
"""

def two_pass_macro_processor():
    # Hardcoded assembly source code containing both definitions and calls
    source_code = [
        "MACRO",
        "INCR &X, &Y",         # First Macro Prototype
        "MOVER AREG, &X",
        "ADD AREG, &Y",
        "MOVEM AREG, &X",
        "MEND",
        "MACRO",
        "DECR &A, &B",         # Second Macro Prototype
        "MOVER BREG, &A",
        "SUB BREG, &B",
        "MOVEM BREG, &A",
        "MEND",
        "START 100",           # Start of actual program
        "READ N1",
        "READ N2",
        "INCR N1, N2",         # Macro Call 1
        "DECR N1, N2",         # Macro Call 2
        "STOP",
        "N1 DS 1",
        "N2 DS 1",
        "END"
    ]

    # --- Data Structures ---
    mnt = {}               # Macro Name Table -> {macro_name: {'pp': param_count, 'mdtp': starting_index}}
    mdt = []               # Macro Definition Table -> List of code instruction strings
    intermediate_code = [] # Source code stripped of macro declarations
    
    # --- PASS 1: Macro Definition ---
    in_macro = False       # Flag to indicate if we are currently reading inside a MACRO block
    is_prototype = False   # Flag to indicate if we are reading the definition prototype (name + args)
    pntab = {}             # Parameter Name Table -> Maps formal parameters to positional (#) values
    
    for line in source_code:
        # Clean commas for easier parameter splitting
        parts = line.replace(",", "").split()
        if not parts: continue

        # Start of a Macro Definition
        if parts[0] == "MACRO":
            in_macro = True
            is_prototype = True
            continue
            
        # Processing inside a macro
        if in_macro:
            # The line immediately after MACRO is the prototype (Macro Name + Parameters)
            if is_prototype:
                name = parts[0]
                params = parts[1:]
                # Add to MNT: parameter count and current size of MDT (which is its future start index)
                mnt[name] = {'pp': len(params), 'mdtp': len(mdt)}
                # Map formal parameters (e.g. '&X') to positional identifiers (e.g. '#1')
                pntab = {param: f"#{i+1}" for i, param in enumerate(params)}
                is_prototype = False
                
            # End of Macro Definition
            elif parts[0] == "MEND":
                mdt.append("MEND") # Store MEND in MDT to know where to stop generating later
                in_macro = False   # Reset flag
                
            # Regular lines inside the macro body
            else:
                # Replace any formal parameters with their mapped positional indices from PNTAB
                new_parts = []
                for p in parts:
                    if p in pntab:
                        new_parts.append(pntab[p])
                    else:
                        new_parts.append(p)
                # Save formatted string to the MDT
                mdt.append(" ".join(new_parts))
                
        # Processing outside of macro (Regular Assembly Code)
        else:
            intermediate_code.append(line)

    # --- PASS 2: Macro Expansion ---
    expanded_code = []
    
    for line in intermediate_code:
        parts = line.replace(",", "").split()
        if not parts: continue
        
        mnemonic = parts[0]
        
        # Check if the mnemonic matches a known Macro in our MNT
        if mnemonic in mnt:
            expanded_code.append(f". ------ Macro Expansion: {mnemonic} ------")
            
            # Identify the actual arguments (e.g. N1, N2) passed in the call
            actual_args = parts[1:]
            
            # Map positional indicators (#1) to the actual parameter elements (N1)
            aptab = {f"#{i+1}": arg for i, arg in enumerate(actual_args)}
            
            # Get the starting index of this macro block from the MNT
            mdtp = mnt[mnemonic]['mdtp']
            
            # Iterate through the MDT starting at 'mdtp' until "MEND" is found
            while mdt[mdtp] != "MEND":
                mdt_line = mdt[mdtp]
                mdt_parts = mdt_line.split()
                
                exp_parts = []
                for p in mdt_parts:
                    # Replace positional indicators with passed argument value
                    if p in aptab:
                        exp_parts.append(aptab[p])
                    else:
                        exp_parts.append(p)
                
                # Format to add comma formatting back in for aesthetics
                if len(exp_parts) >= 3:
                    formatted_line = f"{exp_parts[0]} {exp_parts[1]}, {' '.join(exp_parts[2:])}"
                else:
                    formatted_line = " ".join(exp_parts)
                    
                expanded_code.append("+" + formatted_line) # + marks generated code line
                mdtp += 1
                
            expanded_code.append(f". ------------------------------------")
            
        else:
            # Not a macro, leave code unmodified
            expanded_code.append(line)

    # --- PRINT THE GENERATED TABLES AND OUTPUT ---
    
    print("--- MACRO NAME TABLE (MNT) ---")
    print(f"{'Macro Name':<15} {'# Params':<15} {'MDT Index':<10}")
    for name, info in mnt.items():
        print(f"{name:<15} {info['pp']:<15} {info['mdtp']:<10}")
        
    print("\n--- MACRO DEFINITION TABLE (MDT) ---")
    print(f"{'Index':<10} {'Instruction'}")
    for i, instruction in enumerate(mdt):
        print(f"{i:<10} {instruction}")
        
    print("\n--- FULLY EXPANDED SOURCE CODE (Pass 2 Output) ---")
    for line in expanded_code:
        print(line)


if __name__ == '__main__':
    two_pass_macro_processor()