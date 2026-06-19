def sum_of_squares_of_distinct_counts(nums):
    n = len(nums)
    total = 0
    for i in range(n):
        seen = set()
        for j in range(i, n):
            if nums[j] not in seen:
                seen.add(nums[j])
            total += len(seen) ** 2
    return total

n = int(input("Enter size of array: "))
nums = list(map(int, input("Enter array elements: ").split()))
result = sum_of_squares_of_distinct_counts(nums)
print(f"Sum of squares of distinct counts: {result}")
