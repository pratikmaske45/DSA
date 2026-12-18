def bs(arr,target):
    low = 0 
    high = len(arr) - 1

    while low <= high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid 
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


num = [5,9,17,23,25,45,59,63,71,89]
print(bs(num,63))

