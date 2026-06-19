def count_common_elements(arr1, arr2):
    return len(set(arr1) & set(arr2))

def count_common_elements_with_duplicates(arr1, arr2):
    from collections import Counter
    count1 = Counter(arr1)
    count2 = Counter(arr2)
    common_count = 0
    for element in count1:
        if element in count2:
            common_count += min(count1[element], count2[element])
    return common_count

n1 = int(input("Enter size of array 1: "))
arr1 = list(map(int, input("Enter array 1 elements: ").split()))
n2 = int(input("Enter size of array 2: "))
arr2 = list(map(int, input("Enter array 2 elements: ").split()))
print(f"Common elements (unique): {count_common_elements(arr1, arr2)}")
print(f"Common elements (with duplicates): {count_common_elements_with_duplicates(arr1, arr2)}")
