def find_maximum(nums):
    if not nums:
        return None
    max_val = nums[0]
    for num in nums[1:]:
        if num > max_val:
            max_val = num
    return max_val

def find_max_min(nums):
    if not nums:
        return None, None
    max_val = min_val = nums[0]
    for num in nums[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    return max_val, min_val

n = int(input("Enter size of array: "))
nums = list(map(int, input("Enter array elements: ").split()))
print(f"Maximum: {find_maximum(nums)}")
max_val, min_val = find_max_min(nums)
print(f"Maximum: {max_val}, Minimum: {min_val}")
