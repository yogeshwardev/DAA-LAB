def count_pairs_divisible_by_k(nums, k):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if (nums[i] * nums[j]) % k == 0:
                count += 1
    return count

n = int(input("Enter size of array: "))
nums = list(map(int, input("Enter array elements: ").split()))
k = int(input("Enter k: "))
result = count_pairs_divisible_by_k(nums, k)
print(f"Pairs with product divisible by k: {result}")
