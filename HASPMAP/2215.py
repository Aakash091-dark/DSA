# 2215. Find the Difference of Two Arrays
def deff(nums1, nums2):
    a = sorted(set(nums1) - set(nums2))
    b = sorted(set(nums2) - set(nums1))
    return [a, b]

nums1 = list(map(int, input().split()))
nums2 = list(map(int, input().split()))
print(deff(nums1, nums2))
