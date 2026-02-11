'''def quick(arr):
    if len(arr) <= 1:
        return arr 
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x < pivot]
    right = [x for x in arr[:-1] if x >= pivot]
    return quick(left) + [pivot] + quick(right)'''


def quick(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = []
    right = []
    for i in range(len(arr) - 1):  
        if arr[i] < pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quick(left) + [pivot] + quick(right)

arr = [5, 8, 4, 7, 3, 7, 9, 7]
print(quick(arr)) 
