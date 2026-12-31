# def merge(arr):
#     if len(arr)<=1:
#         return arr 

#     mid = len(arr)//2

#     left = arr[:mid]
#     right = arr[mid:]

#     left = merge(left)
#     right = merge(right)

#     result = []
#     i = 0
#     j = 0

#     while i < len(left) and j < len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i += 1 
#         else:
#             result.append(right[j])
#             j+= 1

#     result.extend(left[i:])
#     result.extend(right[j:])

#     return result 

# arr = list(map(int,input("Enter the numbers with space:").split()))
# arr = merge(arr)
# print("Sorted Array:",arr)





def merge(arr):
    if len(arr)<=1:
        return arr 
    mid = len(arr)//2
    left = arr[:mid]
    right = arr[mid:]

    left = merge(left)
    right = merge(right)

    result = []
    i = 0 
    j = 0 
    while i <len(left) and j < len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+= 1
        else:
            result.append(right[j])
            j+= 1 

    result.extend(left[i:])
    result.extend(right[j:])

    return result 

arr = list(map(int,input("Enter numbers with spaces:").split()))
arr = merge(arr)
print("Sorted Array:",arr)





