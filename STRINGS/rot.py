'''s1 = input()
s2 = input()
if sorted(s1) == sorted(s2):
    print("Yes")
else:
    print("No")'''

'''s1 = input("Enter string 1: ")
s2 = input("Enter string 2: ")
s3 = s2 + s2

if s1 in s3:
    print("Yes, s1 is a rotation of s2")
else:
    print("No, s1 is not a rotation of s2") '''


s1 = input()
s2 = input()

if len(s1) != len(s2):
    print("No")
else:
    n = len(s1)
    for shift in range(n):
        match = True
        for i in range(n):
            if s1[i] != s2[(i + shift) % n]:
                match = False
                break
        if match:
            print("Yes")
            break
    else:
        print("No")
