"""
Unique Paths in Grid - Dynamic Programming.
Count ways to reach bottom-right from top-left in a grid.
Time Complexity: O(m * n)
Space Complexity: O(m * n) or O(n) optimized
"""

def unique_paths(m, n):
    """
    Number of unique paths from top-left to bottom-right in m x n grid.
    
    Rules:
    - Start at (0, 0)
    - End at (m-1, n-1)
    - Can move right or down only
    
    Args:
        m: Number of rows
        n: Number of columns
    
    Returns:
        Number of unique paths
    """
    # dp[i][j] = number of ways to reach cell (i, j)
    dp = [[1] * n for _ in range(m)]
    
    # First row and column have only 1 way (go right or down)
    for i in range(1, m):
        for j in range(1, n):
            # Can reach (i, j) from (i-1, j) or (i, j-1)
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    
    return dp[m-1][n-1]

def unique_paths_space_optimized(m, n):
    """
    Space-optimized version using only O(n) space.
    
    Args:
        m: Number of rows
        n: Number of columns
    
    Returns:
        Number of unique paths
    """
    # Only need previous row
    prev_row = [1] * n
    
    for i in range(1, m):
        curr_row = [1] * n
        for j in range(1, n):
            curr_row[j] = prev_row[j] + curr_row[j-1]
        prev_row = curr_row
    
    return prev_row[n-1]

def unique_paths_combinatorial(m, n):
    """
    Mathematical approach using combinations.
    
    To reach (m-1, n-1) from (0, 0):
    - Need exactly (m-1) down moves and (n-1) right moves
    - Total moves = m + n - 2
    - Choose (m-1) positions for down (or (n-1) for right)
    - Answer = C(m+n-2, m-1) = C(m+n-2, n-1)
    
    Time Complexity: O(m + n)
    Space Complexity: O(1)
    """
    from math import comb
    return comb(m + n - 2, m - 1)

def unique_paths_with_obstacles(grid):
    """
    Count unique paths in grid with obstacles.
    
    Args:
        grid: 2D list where 1 = obstacle, 0 = path
    
    Returns:
        Number of unique paths
    """
    if not grid or grid[0][0] == 1:
        return 0
    
    m, n = len(grid), len(grid[0])
    
    # dp[i][j] = number of ways to reach (i, j)
    dp = [[0] * n for _ in range(m)]
    
    # Initialize first cell
    dp[0][0] = 1
    
    # Initialize first row
    for j in range(1, n):
        if grid[0][j] != 1:
            dp[0][j] = dp[0][j-1]
    
    # Initialize first column
    for i in range(1, m):
        if grid[i][0] != 1:
            dp[i][0] = dp[i-1][0]
    
    # Fill rest of DP table
    for i in range(1, m):
        for j in range(1, n):
            if grid[i][j] != 1:
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
    
    return dp[m-1][n-1]

def enumerate_all_paths(m, n):
    """
    Enumerate all unique paths in the grid.
    
    Args:
        m: Number of rows
        n: Number of columns
    
    Returns:
        List of all paths
    """
    def backtrack(row, col, path):
        if row == m - 1 and col == n - 1:
            paths.append(path[:])
            return
        
        # Move down
        if row + 1 < m:
            path.append('D')
            backtrack(row + 1, col, path)
            path.pop()
        
        # Move right
        if col + 1 < n:
            path.append('R')
            backtrack(row, col + 1, path)
            path.pop()
    
    paths = []
    if m > 0 and n > 0:
        backtrack(0, 0, [])
    
    return paths

# Test cases
if __name__ == "__main__":
    test_cases = [
        (1, 1, 1),
        (2, 2, 2),
        (3, 3, 6),
        (3, 2, 3),
        (4, 3, 10),
        (2, 7, 7),
        (3, 4, 10),
    ]
    
    print("Unique Paths in Grid:")
    print("=" * 70)
    
    for m, n, expected in test_cases:
        result1 = unique_paths(m, n)
        result2 = unique_paths_space_optimized(m, n)
        result3 = unique_paths_combinatorial(m, n)
        
        status = "✓" if result1 == expected else "✗"
        print(f"{status} Grid {m}x{n}:")
        print(f"  DP Method: {result1}")
        print(f"  Space-Optimized: {result2}")
        print(f"  Combinatorial: {result3}")
        print(f"  Expected: {expected}")
        
        assert result1 == expected, f"Test failed"
    
    # Show DP table for small grid
    print("\n" + "=" * 70)
    print("DP Table Visualization (3x3 grid):")
    print("=" * 70)
    
    m, n = 3, 3
    dp = [[1] * n for _ in range(m)]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    
    print("\nDP Table (number of ways to reach each cell):")
    print("   ", end="")
    for j in range(n):
        print(f"Col{j}  ", end="")
    print()
    
    for i in range(m):
        print(f"Row{i} ", end="")
        for j in range(n):
            print(f"{dp[i][j]:4d}  ", end="")
        print()
    
    print(f"\nResult: {dp[m-1][n-1]} unique paths")
    
    # Enumerate paths for small grid
    print("\n" + "=" * 70)
    print("All Paths (2x3 grid):")
    print("=" * 70)
    
    paths = enumerate_all_paths(2, 3)
    for i, path in enumerate(paths, 1):
        path_str = ''.join(path)
        print(f"  {i}. {path_str}")
    
    # Grid with obstacles
    print("\n" + "=" * 70)
    print("Grid with Obstacles:")
    print("=" * 70)
    
    grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0],
    ]
    
    print("\nGrid (1 = obstacle):")
    for row in grid:
        print(" ", row)
    
    result = unique_paths_with_obstacles(grid)
    print(f"\nUnique paths: {result}")
