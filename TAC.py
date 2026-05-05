# Write a program to generate three address code for the simple expression.
"""
DETAILED EXPLANATION:
Three Address Code (TAC) is a form of intermediate code used by compilers.
Each instruction in TAC has at most three operands and typically looks like:
temp_var = operand1 operator operand2

To accurately generate TAC that respects operator precedence (e.g., multiplication 
happens before addition), we follow a two-step algorithm:
1. Infix to Postfix Conversion: Convert the human-readable expression 
   (e.g., A + B * C) into Postfix notation (e.g., A B C * +) using a stack.
2. Postfix to TAC Generation: Evaluate the Postfix expression using a stack. 
   When an operator is encountered, the top two operands are popped off the stack, 
   a new temporary variable (t1, t2...) is created for the operation, and the 
   formula is stored. The temporary variable is then placed back on the stack.
   
OUTPUT EXPLANATION:
Expression: W = A + B * C - D / E
1. B * C evaluates first -> t1
2. D / E evaluates next -> t2
3. A + t1 evaluates next -> t3
4. t3 - t2 evaluates next -> t4
5. Finally, the assignment W = t4 happens.
"""

import re

def generate_three_address_code():
    # Hardcoded simple expression
    expression = "W = A + B * C - D / E"
    
    # Precedence rules for standard operators
    PRECEDENCE = {'=': 0, '+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    
    print(f"--- Original Expression ---")
    print(f"{expression}\n")
    
    # Tokenize the expression: separates variables/numbers and symbols
    # re.findall splits the string into valid alphanumeric tokens or individual operators
    tokens = re.findall(r'[a-zA-Z0-9]+|[+*/\-^=()]', expression)
    
    # --- STEP 1: Convert Infix to Postfix Notation ---
    postfix = []
    op_stack = []
    
    for token in tokens:
        # If token is an operand (variable/number), add directly to output
        if token.isalnum():
            postfix.append(token)
            
        # Left parenthesis pushes to stack
        elif token == '(':
            op_stack.append(token)
            
        # Right parenthesis: pop everything until left parenthesis
        elif token == ')':
            while op_stack and op_stack[-1] != '(':
                postfix.append(op_stack.pop())
            op_stack.pop() # Remove the '(' from stack
            
        # Operator encountered
        else:
            # Pop operators with higher or equal precedence to maintain order of operations
            while (op_stack and op_stack[-1] != '(' and 
                   PRECEDENCE.get(op_stack[-1], 0) >= PRECEDENCE.get(token, 0)):
                postfix.append(op_stack.pop())
            op_stack.append(token)
            
    # Pop any remaining operators in the stack
    while op_stack:
        postfix.append(op_stack.pop())
        
    print("--- Postfix Notation ---")
    print(f"{' '.join(postfix)}\n")

    # --- STEP 2: Generate TAC from Postfix ---
    tac_instructions = []
    eval_stack = []
    temp_counter = 1  # Used to generate t1, t2, t3, etc.
    
    for token in postfix:
        # If it's an operand, push to evaluation stack
        if token.isalnum():
            eval_stack.append(token)
        else:
            # If it's an assignment operator, no new temp is needed
            if token == '=':
                right_operand = eval_stack.pop()
                left_operand = eval_stack.pop()
                tac_instructions.append(f"{left_operand} = {right_operand}")
            
            # For standard math operators
            else:
                right_operand = eval_stack.pop()
                left_operand = eval_stack.pop()
                
                # Generate new temp variable
                temp_var = f"t{temp_counter}"
                temp_counter += 1
                
                # Create the TAC instruction (e.g., t1 = B * C)
                instruction = f"{temp_var} = {left_operand} {token} {right_operand}"
                tac_instructions.append(instruction)
                
                # Push the temp variable back to the stack for further operations
                eval_stack.append(temp_var)
                
    # --- PRINT THE GENERATED TAC ---
    print("--- Three Address Code (TAC) ---")
    for instruction in tac_instructions:
        print(instruction)


if __name__ == '__main__':
    generate_three_address_code()