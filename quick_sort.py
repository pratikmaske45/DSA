# def quick(arr):
#     if len(arr)<=1:
#         return arr
#     pivot = arr[0]
#     left = []
#     right =[]

#     for i in arr[1:]:
#         if i < pivot:
#             left.append(i)
#         else:
#             right.append(i)

#     return quick(left) + [pivot] + quick(right)

# arr = list(map(int,input("Enter the numbers with spaces").split()))
# arr = quick(arr)
# print("Sorted Array",arr)








def quick(arr):
    if len(arr) <= 1:
        return arr 
    pivot = arr[0]
    left = []
    right = []

    for i in arr[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    return quick(left)+[pivot]+quick(right)

arr = list(map(int,input("Enter the numbers with spaces:").split()))
arr = quick(arr)
print("Sorted Array:",arr)





    