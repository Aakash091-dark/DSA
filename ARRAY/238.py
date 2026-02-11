# 238. Product of Array Except Self

def prod(nums):
    n = len(nums)
    r = [1] * n 
    right = 1
    left = 1
    for i in range(n):
        r[i] = left 
        left *= nums[i] 
    for i in range(n-1, -1, -1):
        r[i] *= right 
        right *= nums[i]
    return r 

a = int(input("Enter the size of the array: "))
nums = []
for _ in range(a):
    b = int(input("Enter the element: "))
    nums.append(b)
print(prod(nums))