# 26. Remove Duplicates from Sorted Array

def removeduplicate(nums):
    j = 1 
    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:
            nums[j] = nums[i]
    return j 

nums_size = int(input("Enter the size of the first array: "))

nums = [0] * nums_size

for i in range(nums_size):
    nums[i] = int(input(f"Enter element {i+1} for nums1: "))

a = removeduplicate(nums)
print(a)