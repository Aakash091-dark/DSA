# 1679. Max Number of K-Sum Pairs

def maxx(nums,k):
    nums.sort()
    l, r = 0 , len(nums) - 1
    o = 0 

    while l < r:
        c = nums[l] + nums[r]
        if c == k:
            l += 1
            r -= 1
            o += 1
        elif c < k:
            l += 1
        else:
            r -= 1
    return o 

k = int(input("Enter the number: "))
nums = []
a = int(input("Enter the size of the array: "))
for _ in range(a):
    b = int(input("Enter the elements: "))
    nums.append(b)
print(maxx(nums,k))