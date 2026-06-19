"""
Out of Boundary Paths - Dynamic Programming.
Find the number of ways to move out of a grid boundary.
Time Complexity: O(m * n * maxMoves)
Space Complexity: O(m * n * maxMoves) or O(m * n) with optimization
"""

def out_of_boundary_paths(m, n, maxMoves, startRow, startColumn):
    """
    Count number of ways to move out of an m x n grid in at most maxMoves.
    
    Rules:
    - Start at (startRow, startColumn)
    - Can move in 4 directions (up, down, left, right)
    - Each move counts as 1
    - Count ways to go outside grid boundary
    
    Args:
        m: Number of rows
        n: Number of columns
        maxMoves: Maximum number of moves allowed
        startRow: Starting row
        startColumn: Starting column
    
    Returns:
        Number of ways to go out of boundary modulo 10^9 + 7
    """
    MOD = 10**9 + 7
    
    # Directions: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # Memoization: dp[moves][row][col] = number of ways from (row, col) with 'moves' remaining
    memo = {}
    
    def dfs(row, col, moves):
        """
        DFS with memoization to count paths going out of boundary.
        
        Args:
            row: Current row
            col: Current column
            moves: Remaining moves
        
        Returns:
            Number of ways to go out of boundary
        """
        # Base cases
        if row < 0 or row >= m or col < 0 or col >= n:
            # We've gone out of boundary - 1 way found
            return 1
        
        if moves == 0:
            # No more moves and still inside boundary
            return 0
        
        # Check memo
        if (row, col, moves) in memo:
            return memo[(row, col, moves)]
        
        count = 0
        
        # Try all 4 directions
        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc
            count += dfs(new_row, new_col, moves - 1)
            count %= MOD
        
        memo[(row, col, moves)] = count
        return count
    
    return dfs(startRow, startColumn, maxMoves)

def out_of_boundary_paths_dp_bottom_up(m, n, maxMoves, startRow, startColumn):
    """
    Bottom-up dynamic programming approach.
    
    Time Complexity: O(maxMoves * m * n)
    Space Complexity: O(m * n)
    """
    MOD = 10**9 + 7
    
    # dp[row][col] = number of ways from this cell to go out of boundary
    prev_dp = [[0] * n for _ in range(m)]
    
    # Initialize: any cell on boundary can go out in 1 move
    for i in range(m):
        for j in range(n):
            # Count how many directions lead outside boundary
            if i == 0:
                prev_dp[i][j] += 1  # Up goes out
            if i == m - 1:
                prev_dp[i][j] += 1  # Down goes out
            if j == 0:
                prev_dp[i][j] += 1  # Left goes out
            if j == n - 1:
                prev_dp[i][j] += 1  # Right goes out
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # For each additional move
    for move in range(1, maxMoves):
        curr_dp = [[0] * n for _ in range(m)]
        
        for i in range(m):
            for j in range(n):
                for dr, dc in directions:
                    ni, nj = i + dr, j + dc
                    
                    if 0 <= ni < m and 0 <= nj < n:
                        curr_dp[i][j] = (curr_dp[i][j] + prev_dp[ni][nj]) % MOD
                    else:
                        # This direction goes out of boundary
                        curr_dp[i][j] = (curr_dp[i][j] + 1) % MOD
        
        prev_dp = curr_dp
    
    return prev_dp[startRow][startColumn]

# Test cases
if __name__ == "__main__":
    test_cases = [
        (2, 2, 2, 0, 0),  # 2x2 grid, 2 moves from (0,0)
        (1, 1, 1, 0, 0),  # 1x1 grid, 1 move from (0,0)
        (2, 2, 1, 0, 0),  # 2x2 grid, 1 move from (0,0)
        (3, 3, 3, 1, 1),  # 3x3 grid, 3 moves from (1,1)
    ]
    
    print("Out of Boundary Paths:")
    print("=" * 70)
    
    for m, n, maxMoves, startRow, startCol in test_cases:
        result1 = out_of_boundary_paths(m, n, maxMoves, startRow, startCol)
        result2 = out_of_boundary_paths_dp_bottom_up(m, n, maxMoves, startRow, startCol)
        
        print(f"\nGrid: {m}x{n}, Max Moves: {maxMoves}, Start: ({startRow},{startCol})")
        print(f"  DFS with Memoization: {result1}")
        print(f"  Bottom-Up DP: {result2}")
        
        assert result1 == result2, f"Results don't match! {result1} vs {result2}"
    
    # Detailed example
    print("\n" + "=" * 70)
    print("EXAMPLE BREAKDOWN: 2x2 grid, 2 moves from (0,0)")
    print("=" * 70)
    
    m, n, maxMoves = 2, 2, 2
    grid = [
        ['(0,0)', '(0,1)'],
        ['(1,0)', '(1,1)']
    ]
    
    print(f"\nGrid layout:")
    for row in grid:
        print(" ".join(f"{cell:7}" for cell in row))
    
    print(f"\nStarting from (0,0) with 2 moves:")
    print("- Move 1: Can go Up(out), Down(1,0), Left(out), Right(0,1)")
    print("- Move 2: From each position, can go out or continue")
    print("\nResult: Some paths lead out of boundary")
