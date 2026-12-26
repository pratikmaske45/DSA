def bubble(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swapped = True
        if not swapped:
            break

arr = [98,93,45,18,34,33]
bubble(arr)
print("Sorted Array:",arr)


