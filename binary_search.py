# # def binary_search(arr,target):
# #     low = 0 
# #     high = len(arr)-1

# #     while low<=high:
# #         mid = (low+high)//2 
# #         if arr[mid] == target:
# #             return mid 
# #         elif arr[mid] < target:
# #             low = mid + 1
# #         else:
# #             high = mid - 1 

# # arr = [45,98,33,24,18,63,93]
# # arr.sort()
# # print("Student Roll No.",arr)
# # target = int(input("Enter the Roll No. to search:"))
# # bs = binary_search(arr,target)

# # if bs == None:
# #     print("The Student is not found:")
# # else:
# #     print("The student Roll No.",target,"is found, at index:",bs)











# def binary_search(arr,target):
#     low = 0 
#     high = len(arr)-1

#     while low <= high:
#         mid = (low+high)//2 
#         if arr[mid] == target:
#             return mid 
#         elif arr[mid] < target:
#             low = mid+1
#         else:
#             high = mid - 1 

# arr = [7, 8, 33, 45, 57, 63, 75, 93]
# arr.sort()
# print("array:",arr)
# target = int(input("Enter the number to search:"))
# bs = binary_search(arr,target)
# if bs is None:
#     print("The number is not present:")
# else:
#     print("The number",target,"is present,at index",bs)









def binary(arr,target):
    low = 0 
    high = len(arr)-1

    while low<=high:
        mid = (low+high)//2 
        if arr[mid] == target:
            return mid 
        elif arr[mid]<target:
            low = mid + 1
        else:
            high = mid - 1 


arr = list(map(int,input("Enter array with spaces:").split()))
arr.sort()
print("Array",arr)
target = int(input("Enter the target number:"))
b = binary(arr,target)

if b == None:
    print("Not found:")
else:
    print("Found",target,"at index",b) 