def binary_search(arr,target):
    low = 0 
    high = len(arr)-1

    while low <= high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid 
        elif arr[mid] < target:
            low = mid+1
        else:
            high = mid - 1
    




numbers = [5,9,17,23,25,45,59,63,71,89]

target = int(input("enter roll no. to search:"))
bs = binary_search(numbers,target)
print("Roll numbers:",numbers)
if bs == None:
    print(target,"Not found")
else:
    print("found:",target)
    print("index:",bs)

