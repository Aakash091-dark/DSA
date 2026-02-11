# 1071. Greatest Common Divisor of Strings

def gcdstr(str1, str2):
    if str1 + str2 != str2 + str1 :
        return None 
    
    def gcd(len1, len2):
        while len2:
            len1, len2 = len2, len1 % len2 
        return len1 
    return str1[:gcd(len(str1), len(str2))]
str1 = input("Enter the string1: ")
str2 = input("Enter the string2: ")
a = gcdstr(str1, str2)
print(a)

'''
Cryptography
digital signal processing
factions and rational numbers 
computer graphs 
coding theory 
mathematical problem solving 
alogrithm optimization
blockchain technology 
'''