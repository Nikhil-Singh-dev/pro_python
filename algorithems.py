def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [2,10, 20, 30, 40, 50,60,70]
print(linear_search(arr, 30))  # Output: 2
 # Output: -1

