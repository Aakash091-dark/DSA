def find_nth_char(input1: str, input2: int) -> str:
    decrypted_length = 0
    i = 0
    
    while i < len(input1):
        char = input1[i]
        i += 1
        freq = ''
        
        while i < len(input1) and input1[i].isdigit():
            freq += input1[i]
            i += 1
        
        if freq:
            freq = int(freq)
            decrypted_length += freq
            if input2 <= decrypted_length:
                return char
    
    return "-"
print(find_nth_char("a2b3", 4))  
print(find_nth_char("x1y2z3", 6)) 
print(find_nth_char("a2b3", 6))  
