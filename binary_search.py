def binary_search(arr,target):
    low = 0 
    high = len(arr)-1

    while low <= high:
        mid = (high+low) // 2

        if arr[mid] == target:
            return mid
        elif  arr[mid]<target:
            low = mid + 1
        else:
            high = mid - 1 

    print("not present:")

num = [5,9,17,23,25,45,59,63,71,89]
print("The number is at",binary_search(num,99),"th index")
    

