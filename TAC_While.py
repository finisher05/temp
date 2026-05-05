# Write a program to generate three address code for 1)"while" Loop and 2) Nested "if-else" statements.
"""
DETAILED EXPLANATION:
Three Address Code (TAC) for control flow statements relies on conditional and 
unconditional jumps (goto) to dynamically generated labels. 

1. 'while (condition)' translates to:
   L_START:
       ifFalse condition goto L_END
       [ loop body ]
       goto L_START
   L_END:
   
2. 'if (condition) ... else ...' translates to:
       ifFalse condition goto L_ELSE
       [ if body ]
       goto L_END
   L_ELSE:
       [ else body ]
   L_END:

This script parses simplified, hardcoded pseudo-code blocks and uses a Stack Data Structure
to accurately manage and assign nested labels (L1, L2, etc.) for both While Loops and 
Deeply Nested If-Else conditions.
"""

def generate_tac_for_block(title, source_code):
    # Stack to manage labels for nested structures. 
    # Tuple Format: (block_type, false_jump_label, end_jump_label, has_else_been_seen)
    stack = []
    
    label_counter = 1
    
    # Helper to generate unique labels consecutively (L1, L2, L3, ...)
    def new_label():
        nonlocal label_counter
        label = f"L{label_counter}"
        label_counter += 1
        return label

    # --- PRINT ORIGINAL ---
    print(f"\n========== {title} ==========")
    print("--- Original Pseudo-Code ---")
    
    # Simple formatting map to print the pseudo-code with indentation
    indent = 0
    for line in source_code:
        if line.startswith("end") or line.startswith("else"):
            indent = max(0, indent - 1)
        print("  " * indent + line)
        if line.startswith("while") or line.startswith("if") or line.startswith("else"):
            indent += 1
            
    # --- PROCESS AND GENERATE TAC ---
    print("\n--- Generated Three Address Code (TAC) ---")
    
    for line in source_code:
        # Split the line by the first space to isolate the keyword (e.g., 'while', 'if') from its condition
        parts = line.strip().split(maxsplit=1)
        if not parts: continue
        
        keyword = parts[0].lower()
        
        # --- 1. Handle WHILE Loop ---
        if keyword == "while":
            condition = parts[1] if len(parts) > 1 else ""
            l_start = new_label()  # Label to mark the beginning of the loop (where we return to evaluate condition)
            l_end = new_label()    # Label to jump to if the condition evaluates to False (exiting the loop)
            
            # Print the start label and the conditional jump
            print(f"{l_start}:")
            print(f"    ifFalse {condition} goto {l_end}")
            
            # Push block context so 'endwhile' knows which labels backwards and forwards to use
            # Stack format: ('while', start_label, exit_label, False)
            stack.append(('while', l_start, l_end, False))
            
        elif keyword == "endwhile":
            # Pop the most recent 'while' state from the stack
            block_type, l_start, l_end, _ = stack.pop()
            
            # Print the unconditional jump back to the start label to re-evaluate the loop condition
            print(f"    goto {l_start}")  
            
            # Print the exit label that the loop jumps to when the condition becomes false
            print(f"{l_end}:")            
            
        # --- 2. Handle IF and Nested IF/ELSE ---
        elif keyword == "if":
            condition = parts[1] if len(parts) > 1 else ""
            l_else = new_label()  # Label to jump back to if the IF condition evaluates to False
            l_end = new_label()   # Label to mark the very end of the entire if-else structure
            
            # Print the conditional jump bypassing the 'if' body directly to 'else'
            print(f"    ifFalse {condition} goto {l_else}")
            
            # Push block context so 'else' or 'endif' know which labels to use for closures
            # Stack format: ('if', false_jump_label, end_jump_label, has_else_been_seen)
            stack.append(('if', l_else, l_end, False))
            
        elif keyword == "else":
            # Pop the current 'if' context to transition into the 'else' phase
            block_type, l_else, l_end, _ = stack.pop()
            
            # If the 'if' block executed successfully, we must skip the 'else' block, so jump to end
            print(f"    goto {l_end}")    
            
            # Mark the location indicating the start of the 'else' block logic 
            print(f"{l_else}:")           
            
            # Push context back onto the stack indicating an 'else' block has now taken over
            stack.append(('else', l_else, l_end, True))
            
        elif keyword == "endif":
            # Pop context to finally close out this specific conditional scope
            block_type, l_else, l_end, has_else = stack.pop()
            
            # If no 'else' block was explicitly defined, the initial 'ifFalse' jump must land exactly here
            if not has_else:
                print(f"{l_else}:")
                
            # Always print the end label closure. Both 'if' and 'else' paths eventually funnel down here.
            print(f"{l_end}:")            
            
        # --- 3. Handle Standard Assignments ---
        else:
            # We print standard assignment instructions directly (e.g. x = x + 1).
            # Keeping the exact string focuses implicitly on the conditional GOTO branching mechanics of TAC.
            print(f"    {line.strip()}")

def main():
    # 1. Hardcoded Pseudo-Code showcasing a standard While loop
    source_while = [
        "while i < 10",
        "x = x + 1",
        "i = i + 1",
        "endwhile"
    ]
    
    # 2. Hardcoded Pseudo-Code showcasing a Nested If-Else block
    source_nested_if = [
        "if a < b",
        "if c > d",
        "x = 1",
        "else",
        "x = 2",
        "endif",
        "else",
        "x = 3",
        "endif"
    ]

    generate_tac_for_block("TASK 1: WHILE LOOP", source_while)
    generate_tac_for_block("TASK 2: NESTED IF-ELSE", source_nested_if)

if __name__ == '__main__':
    main()