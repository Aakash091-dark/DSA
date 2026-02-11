# 643. Maximum Average Subarray I

def avg1(nums, k ):
    c = sum(nums[:k])
    m = c
    for i in range(k, len(nums)):
        c = c - nums[i-k] + nums[i]
        m = max(m,c)
    return m / k 

k = int(input("Enter the size of the subarray: "))
nums = []
n = int(input("Enter the size of the array: "))
for _ in range(n):
    a = int(input("Enter the elements: "))
    nums.append(a)
print(avg1(nums,k))