# 80. Remove Duplicates from Sorted Array II
def dup(nums):
    k = 2
    for i in range(2, len(nums)):
        if nums[i] != nums[k-2]:
            nums[k] = nums[i]
            k += 1
    return k 

n = int(input("enter the size of the size: "))
nums = []
for _ in range(n):
    a = int(input("Enter the element: "))
    nums.append(a)
print(dup(nums))