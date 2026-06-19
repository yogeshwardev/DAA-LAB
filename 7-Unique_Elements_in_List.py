def find_unique_elements(nums):
    return list(set(nums))

def find_unique_elements_preserve_order(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

def find_duplicates(nums):
    seen = set()
    duplicates = set()
    for num in nums:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return duplicates

def count_occurrences(nums):
    from collections import Counter
    return dict(Counter(nums))

n = int(input("Enter size of array: "))
nums = list(map(int, input("Enter array elements: ").split()))
print(f"Unique elements: {find_unique_elements(nums)}")
print(f"Unique (ordered): {find_unique_elements_preserve_order(nums)}")
print(f"Duplicates: {find_duplicates(nums)}")
print(f"Counts: {count_occurrences(nums)}")
