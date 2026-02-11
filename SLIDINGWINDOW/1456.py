# 1456. Maximum Number of Vowels in a Substring of Given Length

def num(s, k):
    v = {'a', 'i', 'o', 'e', 'u'}
    m = 0 
    c = 0 
    
    for i in range(k):
        if s[i] in v:
            c += 1
    m = c

    for i in range(k , len(s)):
        if s[i] in v:
            c += 1
        if s[i-k] in v:
            c -= 1
        m = max(m,c)
    return m

s = input("Enter a string: ")
k = int(input("Enter the length of the substring: "))
print(num(s,k))