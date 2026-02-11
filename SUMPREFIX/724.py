# 724. Find Pivot Index

def pivot(nums):
    s = sum(nums)
    l = 0 
    for i, num in enumerate(nums):
        if l == (s - l - num):
            return i 
        l += num
    return -1

n = int(input("Enter the size of the array: "))
nums = []
for _ in range(n):
    a = int(input("Enter the element: "))
    nums.append(a)
print(pivot(nums))