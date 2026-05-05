# Write a program to apply various code optimization techniques for given three address code.
"""
DETAILED EXPLANATION:
This code simulates an Optimizer for Three Address Code (TAC).
It implements four fundamental machine-independent code optimization techniques:

1. Constant Propagation: Replacing variables that hold known constant values 
   with the constants themselves (e.g., if x=5, then y=x+2 becomes y=5+2).
2. Constant Folding: Evaluating expression combinations that contain purely 
   constants at compile-time rather than runtime (e.g., y=5+2 becomes y=7).
3. Algebraic Simplification: Removing mathematically useless operations 
   like adding 0 or multiplying by 1, or reducing 'var * 0' straight to 0.
4. Copy Propagation: If a variable is just a direct copy of another variable 
   (e.g., a=b), subsequent uses of 'a' are replaced directly with 'b'.
"""

def optimize_three_address_code():
    # Hardcoded Three Address Code demonstrating opportunities for optimization
    source_tac = [
        "t1 = 10",         # Assign constant
        "t2 = 5",          # Assign constant
        "t3 = t1 + t2",    # Opportunity: Constant Propagation -> Constant Folding
        "t4 = t3 * 0",     # Opportunity: Constant Propagation -> Algebraic Simplification
        "t5 = x + 0",      # Opportunity: Algebraic Simplification
        "t6 = t5",         # Direct copy
        "y = t6 + 2",      # Opportunity: Copy Propagation
        "z = x + 3"        # No optimization possible
    ]

    print("--- Original Three Address Code (TAC) ---")
    for line in source_tac:
        print(line)

    optimized_tac = []
    
    # Dictionary to keep track of known constants or copies mapped to variables.
    # Layout: { variable_name: current_value_or_reference_variable }
    var_map = {}

    for line in source_tac:
        # Ignore lines without assignment (if any exist)
        if '=' not in line:
            optimized_tac.append(line)
            continue
            
        left, right = line.split('=', 1)
        left_var = left.strip()
        right_expr = right.strip()
        
        # Split expression into generic parts (Operands and Operator)
        parts = right_expr.split()
        
        # --- 1. Constant & Copy Propagation ---
        # Look ahead and swap operand variables with known constants or direct copies
        for i in range(len(parts)):
            if parts[i] in var_map:
                parts[i] = str(var_map[parts[i]])
                
        # --- 2. Constant Folding & Algebraic Simplification ---
        # Standard binary operation (e.g. operand1 operator operand2)
        if len(parts) == 3:
            op1, operator, op2 = parts
            
            # Constant Folding: If both operands are digits, solve it now
            if op1.isdigit() and op2.isdigit():
                val = 0
                if operator == '+': val = int(op1) + int(op2)
                elif operator == '-': val = int(op1) - int(op2)
                elif operator == '*': val = int(op1) * int(op2)
                elif operator == '/': val = int(op1) // int(op2)
                
                var_map[left_var] = str(val)  # Memorize result for future propagation
                optimized_tac.append(f"{left_var} = {val}")
                continue

            # Algebraic Simplification (+ 0)
            if operator == '+':
                if op1 == '0':
                    var_map[left_var] = op2
                    optimized_tac.append(f"{left_var} = {op2}")
                    continue
                elif op2 == '0':
                    var_map[left_var] = op1
                    optimized_tac.append(f"{left_var} = {op1}")
                    continue
                    
            # Algebraic Simplification (* 1, * 0)
            elif operator == '*':
                if op1 == '1':
                    var_map[left_var] = op2
                    optimized_tac.append(f"{left_var} = {op2}")
                    continue
                elif op2 == '1':
                    var_map[left_var] = op1
                    optimized_tac.append(f"{left_var} = {op1}")
                    continue
                elif op1 == '0' or op2 == '0':
                    var_map[left_var] = '0'
                    optimized_tac.append(f"{left_var} = 0")
                    continue
                    
        # --- Direct Assignment Mapping ---
        # Single operand means direct assignment (e.g., t1 = 10, or t6 = t5)
        elif len(parts) == 1:
            val = parts[0]
            var_map[left_var] = val
            optimized_tac.append(f"{left_var} = {val}")
            continue

        # --- Reconstruct line if no fold/simplification occurred ---
        reconstructed_expr = " ".join(parts)
        optimized_tac.append(f"{left_var} = {reconstructed_expr}")
        
    # --- PRINT THE GENERATED TAC ---
    print("\n--- Optimized Three Address Code (TAC) ---")
    for i, original in enumerate(source_tac):
        opt = optimized_tac[i]
        
        # Add side-by-side printing for clarity on what actually changed
        if original != opt:
            print(f"{opt:<15}  # Optimized from: {original}")
        else:
            print(f"{opt:<15}  # Unchanged")

if __name__ == '__main__':
    optimize_three_address_code()