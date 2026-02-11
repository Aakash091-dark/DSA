# 1732. Find the Highest Altitude

def hig(nums):
    c =0 
    m = 0 
    for i in nums:
        c += i 
        m = max(m, c)
    return m 

n = int(input("Enter the size of the array: "))
nums = list(map(int, input("Enter the elements of the array: ").split()))
print(hig(nums))