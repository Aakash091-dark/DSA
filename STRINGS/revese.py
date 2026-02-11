# 151. Reverse Words in a String
def rev(s):
    r = s.split()
    return ' '.join(r[::-1])

s = input("Enter the string: ")
print(rev(s))