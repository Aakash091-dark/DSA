def in_sort(arr):
    n = len(arr)
    for i in range(1,n):
        k = arr[i]
        j = i-1
        while j >= 0 and k < arr[j]:
            arr[j+1] = arr[j]
            j -= 1
        arr[i+1] = k
arr = [40,20,10,30]
in_sort(arr)
print(in_sort(arr))