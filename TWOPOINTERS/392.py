# 392. Is Subsequence

def sub(s,t):
    i , j = 0, 0 
    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1
        j += 1
    return i == len(s)
s = input("Enter the first string: ")
t = input("Enter the second string: ")
print(sub(s,t))