def is_operator(c):
    return c in '+-*/^'

def postfix_to_infix(postfix):
    stack = []
    tokens = list(postfix)  

    for token in tokens:
        if token.isalnum(): 
            stack.append(token)
        elif is_operator(token):
            right = stack.pop()
            left = stack.pop()
            expr = f"({left} {token} {right})"
            stack.append(expr)

    return stack[-1] if stack else ""

postfix_expr = "36+28+*82/35^**"
infix_expr = postfix_to_infix(postfix_expr)
print("Infix Expression:", infix_expr)
