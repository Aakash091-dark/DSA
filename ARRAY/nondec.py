#88. Merge Sorted Array

from typing import List

def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    nums1[m:m+n] = nums2
    nums1.sort()

nums1_size = int(input("Enter the size of the first array: "))
nums2_size = int(input("Enter the size of the second array: "))

nums1 = [0] * nums1_size
nums2 = [0] * nums2_size

for i in range(nums1_size):
    nums1[i] = int(input(f"Enter element {i+1} for nums1: "))
for i in range(nums2_size):
    nums2[i] = int(input(f"Enter element {i+1} for nums2: "))

m = int(input("Enter the number of valid elements in the first array: "))
n = int(input("Enter the number of valid elements in the second array: "))

merge(nums1, m, nums2, n)

print("Merged array:", nums1)
