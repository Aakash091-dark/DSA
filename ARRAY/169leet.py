# 169. Majority Element

def maj(nums):
    nums.sort()
    n = len(nums)
    return nums[n//2]

n = int(input("Enter the size of the array: "))
nums = []
for _ in range(n):
    a = int(input("Enter the elements: "))
    nums.append(a)
print(maj(nums))