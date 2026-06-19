"""
Large Groups in String.
Find all groups of consecutive identical characters with length >= 3.
Time Complexity: O(n)
Space Complexity: O(1) excluding output
"""

def large_groups_positions(s):
    """
    Find all large groups (3+ consecutive identical characters).
    
    Args:
        s: Input string
    
    Returns:
        List of [start_index, end_index] for each large group
    """
    if not s:
        return []
    
    groups = []
    i = 0
    
    while i < len(s):
        j = i
        
        # Find the end of consecutive identical characters
        while j < len(s) and s[j] == s[i]:
            j += 1
        
        # Group size is j - i
        group_size = j - i
        
        # If group size >= 3, it's a large group
        if group_size >= 3:
            groups.append([i, j - 1])
        
        i = j
    
    return groups

def large_groups_positions_two_pointer(s):
    """
    Alternative implementation using two pointers.
    """
    if not s:
        return []
    
    groups = []
    start = 0
    
    for end in range(1, len(s)):
        if s[end] != s[end - 1]:
            # Group from start to end-1
            if end - start >= 3:
                groups.append([start, end - 1])
            start = end
    
    # Don't forget the last group
    if len(s) - start >= 3:
        groups.append([start, len(s) - 1])
    
    return groups

def large_groups_with_details(s):
    """
    Find large groups with additional details.
    """
    groups = []
    i = 0
    
    while i < len(s):
        j = i
        
        while j < len(s) and s[j] == s[i]:
            j += 1
        
        group_size = j - i
        
        if group_size >= 3:
            groups.append({
                'character': s[i],
                'start': i,
                'end': j - 1,
                'length': group_size,
                'substring': s[i:j]
            })
        
        i = j
    
    return groups

def find_groups_by_threshold(s, threshold=3):
    """
    Find groups with custom threshold (default 3).
    
    Args:
        s: Input string
        threshold: Minimum group size
    
    Returns:
        List of [start_index, end_index] for groups of size >= threshold
    """
    if not s or threshold < 1:
        return []
    
    groups = []
    i = 0
    
    while i < len(s):
        j = i
        
        while j < len(s) and s[j] == s[i]:
            j += 1
        
        if j - i >= threshold:
            groups.append([i, j - 1])
        
        i = j
    
    return groups

def analyze_string_groups(s):
    """
    Analyze and display all groups in the string.
    """
    result = {
        'string': s,
        'length': len(s),
        'groups': []
    }
    
    i = 0
    while i < len(s):
        j = i
        
        while j < len(s) and s[j] == s[i]:
            j += 1
        
        group_info = {
            'character': s[i],
            'start': i,
            'end': j - 1,
            'length': j - i,
            'is_large': (j - i) >= 3
        }
        result['groups'].append(group_info)
        
        i = j
    
    return result

# Test cases
if __name__ == "__main__":
    test_cases = [
        ("abc", []),
        ("abcdddeeeeaabbbcd", [[3, 5], [6, 9], [12, 14]]),
        ("abcdddeeeeaabbbcd", [[3, 5], [6, 9], [12, 14]]),
        ("aaa", [[0, 2]]),
        ("aaabbbccc", [[0, 2], [3, 5], [6, 8]]),
        ("aabbbcccdddd", [[1, 3], [4, 6], [7, 10]]),
        ("", []),
        ("aa", []),
    ]
    
    print("Large Groups in String:")
    print("=" * 70)
    
    for s, expected in test_cases:
        result1 = large_groups_positions(s)
        result2 = large_groups_positions_two_pointer(s)
        
        status = "✓" if result1 == expected else "✗"
        print(f"\n{status} String: '{s}'")
        print(f"  Method 1 (Single pointer): {result1}")
        print(f"  Method 2 (Two pointer): {result2}")
        if expected:
            print(f"  Expected: {expected}")
            
            # Show which characters form groups
            for start, end in result1:
                print(f"    Group [{start}:{end+1}] = '{s[start:end+1]}'")
        
        assert result1 == expected, f"Test failed for '{s}'"
    
    # Detailed analysis
    print("\n" + "=" * 70)
    print("Detailed Analysis:")
    print("=" * 70)
    
    s = "aaabbbccccdd"
    analysis = analyze_string_groups(s)
    
    print(f"\nString: '{analysis['string']}'")
    print(f"Length: {analysis['length']}")
    print("\nGroups:")
    
    for group in analysis['groups']:
        label = "[LARGE]" if group['is_large'] else "[small]"
        print(f"  {label} Position [{group['start']}:{group['end']+1}]: "
              f"'{group['character'] * group['length']}' (length {group['length']})")
    
    # Show all large groups
    large = [g for g in analysis['groups'] if g['is_large']]
    print(f"\nLarge groups (length >= 3): {len(large)}")
    for i, group in enumerate(large, 1):
        print(f"  {i}. [{group['start']}, {group['end']}]")
    
    # Custom threshold
    print("\n" + "=" * 70)
    print("Groups by Custom Threshold:")
    print("=" * 70)
    
    s = "aaabbbccccdd"
    for threshold in [2, 3, 4, 5]:
        groups = find_groups_by_threshold(s, threshold)
        print(f"\nThreshold >= {threshold}: {groups}")
