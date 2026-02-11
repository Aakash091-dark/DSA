def NSG(arr):

    stack = []
    r = [-1] * len(arr)
    for i in range(len(arr) - 1, -1,-1):
        while stack and stack[-1] <= arr[i]:
            stack.pop()
        if stack:
            r[i] = stack[-1]
        stack.append(arr[i])
    return r 

arr = [4,5,2,10,8]
print(NSG(arr))
