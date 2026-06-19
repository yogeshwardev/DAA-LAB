def sort_and_find_max(nums):
    if not nums:
        return None
    sorted_nums = sorted(nums)
    return sorted_nums[-1]

def bubble_sort_and_find_max(nums):
    if not nums:
        return None
    arr = nums.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr[-1]

n = int(input("Enter size of array: "))
nums = list(map(int, input("Enter array elements: ").split()))
print(f"Sorted max: {sort_and_find_max(nums)}")
print(f"Bubble sort max: {bubble_sort_and_find_max(nums)}")
