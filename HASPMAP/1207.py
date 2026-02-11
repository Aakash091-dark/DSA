# 1207. Unique Number of Occurrences

from collections import Counter

def occ(arr):
    freq = Counter(arr)
    return len(set(freq.values())) == len(freq)

arr = list(map(int , input().split()))
print(occ(arr))