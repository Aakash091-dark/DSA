# 1004. Max Consecutive Ones III

def con(nums,k):
    l = 0 
    m = 0 

    for r in range(len(nums)):
        if nums[r] == 0:
            k -= 1
        if k < 0:
            if nums[l] == 0:
                k += 1
            l += 1
    return r - l + 1

nums = []
k = int(input("Enter the number of 0s you want to flip: "))
a = int(input("Enter the size of the array: "))
for _ in range(a):
    b = int(input("Enter the binary elements: "))
    nums.append(b)
print(con(nums,k))