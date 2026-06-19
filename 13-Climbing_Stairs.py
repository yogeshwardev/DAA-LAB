"""
Climbing Stairs - Dynamic Programming.
Count ways to climb n stairs taking 1 or 2 steps at a time.
Time Complexity: O(n)
Space Complexity: O(1) optimized or O(n) with array
"""

def climb_stairs(n):
    """
    Number of distinct ways to climb n stairs.
    
    Rules:
    - Start at step 0
    - Can take 1 step or 2 steps at a time
    - Reach step n
    
    This is essentially the Fibonacci sequence:
    - climb_stairs(1) = 1 (only one way: [1])
    - climb_stairs(2) = 2 (ways: [1,1], [2])
    - climb_stairs(n) = climb_stairs(n-1) + climb_stairs(n-2)
    
    Args:
        n: Number of stairs
    
    Returns:
        Number of distinct ways to climb n stairs
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    
    # Space-optimized: only keep track of last two values
    prev2 = 1  # Ways to climb 1 stair
    prev1 = 2  # Ways to climb 2 stairs
    
    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current
    
    return prev1

def climb_stairs_with_array(n):
    """
    Dynamic programming with full array for visualization.
    
    Args:
        n: Number of stairs
    
    Returns:
        List showing ways to climb each step, final result
    """
    if n <= 0:
        return [], 0
    
    # dp[i] = number of ways to climb i stairs
    dp = [0] * (n + 1)
    dp[0] = 1  # 1 way to stay at bottom (do nothing)
    dp[1] = 1  # 1 way to climb 1 stair: [1]
    
    for i in range(2, n + 1):
        # Can reach step i from step (i-1) by taking 1 step
        # Or from step (i-2) by taking 2 steps
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp, dp[n]

def climb_stairs_recursive_memo(n, memo=None):
    """
    Recursive solution with memoization.
    
    Args:
        n: Number of stairs
        memo: Dictionary for memoization
    
    Returns:
        Number of distinct ways
    """
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
    
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    
    memo[n] = climb_stairs_recursive_memo(n-1, memo) + climb_stairs_recursive_memo(n-2, memo)
    return memo[n]

def climb_stairs_enumerate_paths(n):
    """
    Enumerate all possible paths to climb n stairs.
    
    Args:
        n: Number of stairs
    
    Returns:
        List of all possible paths
    """
    def backtrack(current_step, path):
        if current_step == n:
            paths.append(path[:])
            return
        
        if current_step + 1 <= n:
            path.append(1)
            backtrack(current_step + 1, path)
            path.pop()
        
        if current_step + 2 <= n:
            path.append(2)
            backtrack(current_step + 2, path)
            path.pop()
    
    paths = []
    backtrack(0, [])
    return paths

# Test cases
if __name__ == "__main__":
    test_cases = [
        (0, 0),
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 5),
        (5, 8),
        (6, 13),
        (10, 89),
    ]
    
    print("Climbing Stairs - Number of Ways:")
    print("=" * 70)
    
    for n, expected in test_cases:
        result1 = climb_stairs(n)
        result2 = climb_stairs_recursive_memo(n)
        
        status = "✓" if result1 == expected else "✗"
        print(f"{status} n={n}: {result1} ways (expected: {expected})")
        assert result1 == result2, f"Results don't match for n={n}"
    
    # Show DP array
    print("\n" + "=" * 70)
    print("Dynamic Programming Array Visualization:")
    print("=" * 70)
    
    for n in range(1, 8):
        dp, result = climb_stairs_with_array(n)
        print(f"\nn = {n}:")
        print(f"  DP array: {dp[1:]}")
        print(f"  Ways: {result}")
    
    # Enumerate paths for small n
    print("\n" + "=" * 70)
    print("All Possible Paths:")
    print("=" * 70)
    
    for n in range(1, 6):
        paths = climb_stairs_enumerate_paths(n)
        print(f"\nn = {n} (Total: {len(paths)} ways):")
        for i, path in enumerate(paths, 1):
            print(f"  {i}. {path} (sum={sum(path)})")
    
    # Fibonacci connection
    print("\n" + "=" * 70)
    print("Connection to Fibonacci Sequence:")
    print("=" * 70)
    
    print("\nFibonacci:     ", end="")
    fib = [1, 1]
    for _ in range(8):
        fib.append(fib[-1] + fib[-2])
    print(fib[:10])
    
    print("Climbing(n):   ", end="")
    climb = [climb_stairs(i) for i in range(0, 10)]
    print(climb)
    
    print("\nclimb_stairs(n) = Fib(n+1)")
