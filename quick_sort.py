def quick(arr):
    if len(arr)<=1:
        return arr
    pivot = arr[0]
    left = []
    right =[]

    for i in arr[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    return quick(left) + [pivot] + quick(right)

arr = list(map(int,input("Enter the numbers with spaces").split()))
arr = quick(arr)
print("Sorted Array",arr)
def merge(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    left = merge(left)
    right = merge(right)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


arr = [28, 17, 44, 5, 10, 81, 11]
result = merge(arr)
print("Sorted Array:", result)