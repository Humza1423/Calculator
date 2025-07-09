

#tokenizer
def tokenize(expression: str):
    i=0
    tokens=[]
   
    while i<len(expression):
        if expression[i] == "-" and (i == 0 or expression[i-1] in "+-*/("):
            num="-"
            i+=1
            while i<len(expression) and (expression[i].isdigit() or expression[i] == "."):
                num+=expression[i]
                i+=1
            tokens.append(num)
            continue 
        if expression[i]== " ":
            i+=1
            continue
        elif expression[i] in "+-*/()":
            tokens.append(expression[i])
            i+=1
        elif expression[i].isdigit():
            num=""
            while i<len(expression) and (expression[i].isdigit() or expression[i] == "."):
                num+=expression[i]
                i+=1
            tokens.append(num)    
            


    return tokens
#doing the math
def apply_operator(operators, values):
    op = operators.pop()    # Get the last operator
    right = values.pop()    # Right-hand side
    left = values.pop()     # Left-hand side

    if op == '+':
        values.append(left + right)
    elif op == '-':
        values.append(left - right)
    elif op == '*':
        values.append(left * right)
    elif op == '/':
        values.append(left / right)
#pushing the tokens into values or operators in order
def evaluate(tokens):
    values = []
    operators = []
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    for token in tokens:
        if token.replace('.', '', 1).lstrip('-').isdigit():
            values.append(float(token))
            # print("PUSH number to values:", token)
        elif token in "+-*/":
            while (operators and operators[-1] != '(' and precedence[operators[-1]] >= precedence[token]):
                apply_operator(operators, values)
                print(values)
            operators.append(token) 
            
        elif token =='(':
            operators.append(token)
        elif token == ")":
            while operators and operators[-1] != "(": #until we hit the end of the bracket do the math
                apply_operator(operators, values)
            operators.pop() #removing the "("
        
    return values[0]

def calculate(expr):
    tokens = tokenize(expr)
    print("TOKENS:", tokens)
    return evaluate(tokens)



#tokenizer
def tokenize(expression: str):
    i=0
    tokens=[]
   
    while i<len(expression):
        if expression[i] == "-" and (i == 0 or expression[i-1] in "+-*/("):
            num="-"
            i+=1
            while i<len(expression) and (expression[i].isdigit() or expression[i] == "."):
                num+=expression[i]
                i+=1
            tokens.append(num)
            continue 
        if expression[i]== " ":
            i+=1
            continue
        elif expression[i] in "+-*/()":
            tokens.append(expression[i])
            i+=1
        elif expression[i].isdigit():
            num=""
            while i<len(expression) and (expression[i].isdigit() or expression[i] == "."):
                num+=expression[i]
                i+=1
            tokens.append(num)    
            


    return tokens
#doing the math
def apply_operator(operators, values):
    op = operators.pop()    # Get the last operator
    right = values.pop()    # Right-hand side
    left = values.pop()     # Left-hand side

    if op == '+':
        values.append(left + right)
    elif op == '-':
        values.append(left - right)
    elif op == '*':
        values.append(left * right)
    elif op == '/':
        values.append(left / right)
#pushing the tokens into values or operators in order
def evaluate(tokens):
    values = []
    operators = []
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    for token in tokens:
        if token.replace('.', '', 1).lstrip('-').isdigit():
            values.append(float(token))
            # print("PUSH number to values:", token)
        elif token in "+-*/":
            while (operators and operators[-1] != '(' and precedence[operators[-1]] >= precedence[token]):
                apply_operator(operators, values)
                # print(values)
            operators.append(token) 
            
        elif token =='(':
            operators.append(token)
        elif token == ")":
            while operators and operators[-1] != "(": #until we hit the end of the bracket do the math
                apply_operator(operators, values)
            operators.pop() #removing the "("
        

    while operators:
        apply_operator(operators, values)

    return values[0]

def calculate(expr):
    tokens = tokenize(expr)
    print("TOKENS:", tokens)
    return evaluate(tokens)

print(calculate("(4 * 3)/(-2 + 2 * 2)"))  
