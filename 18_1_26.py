def linear_search(arr,target):
    for index in range(len(arr)):
        if arr[index] == target:
            return index
    else:
        return -1
    
list = [5,10,15,20,25,30]

linear_search_result = linear_search(list,15)

print(linear_search_result)
