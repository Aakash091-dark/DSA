def vaildpar(s):

    stack = []
    dict = {'(': ')', '[': ']', '{': '}'}

    for char in s:
        if char in dict.keys():
            stack.append(char)
        elif char in dict.values():
            if not stack or dict[stack.pop()] != char:
                return False
    return len(stack) == 0

print(vaildpar("{[()]}"))  
print(vaildpar("{[(])}"))  
