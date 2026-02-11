# 11. Container With Most Water

def most(h):
    l, r = 0 , len(h) - 1
    a = 0 
    while l < r:
        a = max(a, (r - l) * min(h[l], h[r]))
        if h[l] < h[r]:
            l += 1
        else:
            r -= 1
    return a

h = [] 
n = int(input("Enter the size of the array: "))
for _ in range(n):
    b = int(input("Enter the elements: "))
    h.append(b)
print(most(h))