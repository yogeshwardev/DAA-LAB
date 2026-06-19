def bubble_sort(arr):
    result = arr.copy()
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result

n = int(input("Enter size of array: "))
arr = list(map(int, input("Enter array elements: ").split()))
sorted_arr = bubble_sort(arr)
print(f"Original: {arr}")
print(f"Sorted: {sorted_arr}")
