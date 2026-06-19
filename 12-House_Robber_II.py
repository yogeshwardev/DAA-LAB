"""
House Robber II - Dynamic Programming.
Rob houses in a circular arrangement without robbing adjacent houses.
Time Complexity: O(n)
Space Complexity: O(n) or O(1) with optimization
"""

def rob_house_robber_ii(nums):
    """
    Maximum money that can be robbed from houses arranged in a circle.
    
    Rules:
    - Houses are in a circle (first and last are adjacent)
    - Cannot rob two adjacent houses
    - Must choose which houses to rob
    
    Approach: Since first and last are adjacent, we have two scenarios:
    1. Rob houses from index 0 to n-2 (exclude last)
    2. Rob houses from index 1 to n-1 (exclude first)
    Take maximum of both scenarios.
    
    Args:
        nums: List of money in each house
    
    Returns:
        Maximum money that can be robbed
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return max(nums[0], nums[1])
    
    def max_rob_linear(houses):
        """
        Rob maximum from linear arrangement.
        """
        if not houses:
            return 0
        if len(houses) == 1:
            return houses[0]
        
        # dp[i] = maximum money robbed up to house i
        prev2 = 0  # dp[i-2]
        prev1 = 0  # dp[i-1]
        
        for money in houses:
            # Either rob this house + best from 2 houses back
            # Or don't rob and take best from last house
            current = max(money + prev2, prev1)
            prev2 = prev1
            prev1 = current
        
        return prev1
    
    # Case 1: Exclude last house (can rob first)
    case1 = max_rob_linear(nums[:-1])
    
    # Case 2: Exclude first house (can rob last)
    case2 = max_rob_linear(nums[1:])
    
    return max(case1, case2)

def rob_house_robber_ii_with_dp_array(nums):
    """
    Alternative implementation with full DP array for clarity.
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return max(nums[0], nums[1])
    
    def max_rob_with_array(houses):
        n = len(houses)
        if n == 0:
            return 0
        if n == 1:
            return houses[0]
        
        # dp[i] = max money robbed from first i houses
        dp = [0] * n
        dp[0] = houses[0]
        dp[1] = max(houses[0], houses[1])
        
        for i in range(2, n):
            # Either rob house i and add to best from i-2
            # Or don't rob and take best from i-1
            dp[i] = max(houses[i] + dp[i-2], dp[i-1])
        
        return dp[n-1]
    
    # Case 1: Houses 0 to n-2 (exclude last)
    case1 = max_rob_with_array(nums[:-1])
    
    # Case 2: Houses 1 to n-1 (exclude first)
    case2 = max_rob_with_array(nums[1:])
    
    return max(case1, case2)

def rob_house_robber_ii_with_steps(nums):
    """
    Version that shows step-by-step solution process.
    """
    if not nums:
        return 0, [], []
    if len(nums) == 1:
        return nums[0], [0], [nums[0]]
    if len(nums) == 2:
        return max(nums), [0 if nums[0] > nums[1] else 1], nums
    
    def rob_linear_with_choices(houses):
        n = len(houses)
        dp = [0] * n
        choices = [0] * n
        
        dp[0] = houses[0]
        choices[0] = 1  # Rob first house
        
        dp[1] = max(houses[0], houses[1])
        choices[1] = 1 if houses[1] >= houses[0] else 0
        
        for i in range(2, n):
            if houses[i] + dp[i-2] > dp[i-1]:
                dp[i] = houses[i] + dp[i-2]
                choices[i] = 1  # Rob this house
            else:
                dp[i] = dp[i-1]
                choices[i] = 0  # Don't rob this house
        
        return dp[n-1], choices
    
    case1_max, case1_choices = rob_linear_with_choices(nums[:-1])
    case2_max, case2_choices = rob_linear_with_choices(nums[1:])
    
    if case1_max >= case2_max:
        return case1_max, case1_choices, nums[:-1]
    else:
        return case2_max, case2_choices, nums[1:]

# Test cases
if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 1], 4),        # Rob 1 + 3
        ([2, 3, 2], 3),           # Rob only 3
        ([1, 2, 1, 1], 2),        # Rob 1 + 1 (but not adjacent)
        ([1], 1),                 # Single house
        ([1, 2], 2),              # Two houses
        ([5, 3, 4, 11, 2], 16),   # Rob 5 + 11
    ]
    
    print("House Robber II - Circular Arrangement:")
    print("=" * 70)
    
    for nums, expected in test_cases:
        result = rob_house_robber_ii(nums)
        result2 = rob_house_robber_ii_with_dp_array(nums)
        
        status = "✓" if result == expected else "✗"
        print(f"\n{status} Houses: {nums}")
        print(f"  Method 1 (Space-optimized): {result}")
        print(f"  Method 2 (Array-based): {result2}")
        print(f"  Expected: {expected}")
        
        assert result == expected, f"Test failed for {nums}"
    
    # Detailed example
    print("\n" + "=" * 70)
    print("DETAILED EXAMPLE: [1, 2, 3, 1]")
    print("=" * 70)
    
    nums = [1, 2, 3, 1]
    print(f"\nCircular arrangement: {nums} (first and last are adjacent)")
    print("\nScenario 1: Exclude last house (1) -> [1, 2, 3]")
    print("  Can rob: 1 + 3 = 4")
    
    print("\nScenario 2: Exclude first house (1) -> [2, 3, 1]")
    print("  Can rob: 2 + 1 = 3 OR 3 = 3")
    
    print(f"\nMaximum: {rob_house_robber_ii(nums)}")
