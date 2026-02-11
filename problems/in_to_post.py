def precedence(op):
    if op == "^":
        return 3
    elif op in ("*", "/"):
        return 2
    elif op in ("+", "-"):
        return 1
    return 0


def is_operator(c):
    return c in "+-*/^"


def infix_to_postfix(expression):
    stack = []
    output = []

    tokens = expression.split() 

    for token in tokens:
        if token.isnumeric():
            output.append(token)
        elif token.isalpha():
            output.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()  
        elif is_operator(token):
            while (
                stack
                and stack[-1] != "("
                and (
                    (precedence(token) < precedence(stack[-1]))
                    or (precedence(token) == precedence(stack[-1]) and token != "^")
                )
            ):
                output.append(stack.pop())
            stack.append(token)

    while stack:
        output.append(stack.pop())

    return "".join(output)


def new_func(infix_to_postfix):
    expression = "( ( 3 + 6 ) * ( 2 + 8 ) ) * ( ( 8 / 2 ) * ( 3 ^ 5 ) )"
    postfix = infix_to_postfix(expression)
    print("Postfix Expression:", postfix)

new_func(infix_to_postfix)


