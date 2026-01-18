def binary_search(arr,target):
    left = 0
    right = len(arr) -1

    while left <= right:
        mid = (left+right)//2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        
        else:
            right = mid -1
    
    return -1

rolls = [101, 104, 107, 109, 112, 115, 118]

binary_search_result = binary_search(rolls,109)
print(binary_search_result)
