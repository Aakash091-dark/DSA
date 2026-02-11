# 334. Increasing Triplet Subsequence 

def trip(nums):
    a = float('inf')
    b = float('inf')
    for num in nums:
        if num <= a:
            a = num 
        elif num <= b:
            b = num 
        else: return True 
    return False 

n = int(input("Enter the size of the array: "))
nums = []
for _ in range(n):
    c = int(input("Enter the elments: "))
    nums.append(c)
print(trip(nums))