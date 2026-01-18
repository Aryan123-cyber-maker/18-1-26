def find_peak(arr):
    left = 0
    right = len(arr) - 1

    while left<right:
        mid = (left+right)//2

        if arr[mid] < arr[mid+1]:
            left = mid+1
        else: 
            right = mid

    return left


temps = [18, 22, 27, 31, 35, 33, 29, 24, 20]

index = find_peak(temps)
print(index)
print(temps[index])