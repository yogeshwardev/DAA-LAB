"""
Sort Array in O(n log n) using Merge Sort and Quick Sort.
Time Complexity: O(n log n) average and worst case (merge sort)
Space Complexity: O(n) for merge sort, O(log n) for quick sort
"""

def merge_sort(arr):
    """
    Merge sort implementation.
    
    Principle: Divide array in half, recursively sort each half,
    then merge the sorted halves.
    
    Time Complexity: O(n log n) - Best, Average, Worst
    Space Complexity: O(n) - Extra space for merging
    Stability: Stable - maintains relative order of equal elements
    
    Args:
        arr: List to sort
    
    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr
    
    # Divide
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    
    # Conquer
    left = merge_sort(left)
    right = merge_sort(right)
    
    # Combine
    return merge(left, right)

def merge(left, right):
    """
    Merge two sorted lists.
    
    Args:
        left: First sorted list
        right: Second sorted list
    
    Returns:
        Merged sorted list
    """
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

def quick_sort(arr):
    """
    Quick sort implementation.
    
    Principle: Choose pivot, partition array around pivot,
    recursively sort partitions.
    
    Time Complexity: O(n log n) average, O(n²) worst
    Space Complexity: O(log n) - Recursive call stack
    Stability: Not stable by default
    
    Args:
        arr: List to sort
    
    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

def quick_sort_inplace(arr, low=0, high=None):
    """
    Quick sort in-place with better space efficiency.
    
    Args:
        arr: List to sort (modified in-place)
        low: Low index
        high: High index
    """
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pivot_index = partition(arr, low, high)
        quick_sort_inplace(arr, low, pivot_index - 1)
        quick_sort_inplace(arr, pivot_index + 1, high)
    
    return arr

def partition(arr, low, high):
    """
    Partition array around pivot for quick sort.
    """
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def heap_sort(arr):
    """
    Heap sort implementation.
    
    Time Complexity: O(n log n)
    Space Complexity: O(1)
    Stability: Not stable
    """
    def heapify(n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        if left < n and arr[left] > arr[largest]:
            largest = left
        
        if right < n and arr[right] > arr[largest]:
            largest = right
        
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(n, largest)
    
    result = arr.copy()
    n = len(result)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    
    # Extract elements from heap
    for i in range(n - 1, 0, -1):
        result[0], result[i] = result[i], result[0]
        heapify(i, 0)
    
    return result

# Test cases
if __name__ == "__main__":
    test_cases = [
        [5, 2, 8, 1, 9],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3],
        [],
        [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5],
        [-5, -2, 0, 3, -1, 10],
    ]
    
    print("O(n log n) Sorting Algorithms:")
    print("=" * 70)
    
    for arr in test_cases:
        merged = merge_sort(arr)
        quick = quick_sort(arr)
        heaped = heap_sort(arr)
        
        print(f"\nInput:      {arr}")
        print(f"Merge Sort: {merged}")
        print(f"Quick Sort: {quick}")
        print(f"Heap Sort:  {heaped}")
        
        # Verify all are correct
        expected = sorted(arr)
        assert merged == expected, f"Merge sort failed: {merged}"
        assert quick == expected, f"Quick sort failed: {quick}"
        assert heaped == expected, f"Heap sort failed: {heaped}"
    
    # Complexity comparison
    print("\n" + "=" * 70)
    print("COMPLEXITY COMPARISON")
    print("=" * 70)
    
    algorithms = {
        "Merge Sort": {"Best": "O(n log n)", "Avg": "O(n log n)", "Worst": "O(n log n)", "Space": "O(n)", "Stable": "Yes"},
        "Quick Sort": {"Best": "O(n log n)", "Avg": "O(n log n)", "Worst": "O(n²)", "Space": "O(log n)", "Stable": "No"},
        "Heap Sort": {"Best": "O(n log n)", "Avg": "O(n log n)", "Worst": "O(n log n)", "Space": "O(1)", "Stable": "No"},
        "Bubble Sort": {"Best": "O(n)", "Avg": "O(n²)", "Worst": "O(n²)", "Space": "O(1)", "Stable": "Yes"},
    }
    
    print(f"\n{'Algorithm':<15} {'Best':<12} {'Average':<12} {'Worst':<12} {'Space':<10} {'Stable':<8}")
    print("-" * 70)
    
    for algo, comp in algorithms.items():
        print(f"{algo:<15} {comp['Best']:<12} {comp['Avg']:<12} {comp['Worst']:<12} {comp['Space']:<10} {comp['Stable']:<8}")
