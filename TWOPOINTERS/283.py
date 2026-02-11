# 283. Move Zeroes
def move(nums):
    l = 0 
    for r in range(len(nums)):
        if nums[r] != 0:
            nums[r], nums[l] = nums[l], nums[r]
            l += 1
    return nums 

a = int(input("Enter the size of the array: "))
nums= []
for _ in range(a):
    b = int(input("Enter the elements: "))
    nums.append(b)
print(move(nums))