
def prefix_sum(arr, start_index, end_index):
    
    for index in range(1, len(arr)):
            arr[index] = arr[index - 1] + arr[index]
    
    if start_index == 0:
        return arr[end_index]
    else:
        return arr[end_index] - arr[start_index - 1]

arr = [1,2,3,4,5]
print(prefix_sum([2, 4, 6, 8, 10], 0, 2))
print(prefix_sum([2, 4, 6, 8, 10], 1, 3))
print(prefix_sum([2, 4, 6, 8, 10], 2, 4))