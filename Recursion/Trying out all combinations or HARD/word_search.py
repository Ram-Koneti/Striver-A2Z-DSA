"""
Problem:
79. Word Search

Source:
LeetCode

Link:
https://leetcode.com/problems/word-search/

Approach:
Use DFS + Backtracking to search for the word in the grid.

Start DFS from every cell in the board.

For each cell:
1. Check whether it matches the current character.
2. If it does not match or is already visited, return False.
3. Mark the cell as visited by adding its coordinates to path.
4. Explore all four directions:
   - Top
   - Bottom
   - Left
   - Right
5. Backtrack by removing the cell from path.

Base Cases:
1. If ind == len(word), the complete word is found.
   Return True.
2. If the current position is out of bounds, return False.
3. If the character does not match or the cell is already
   visited, return False.

Time Complexity:
O(m * n * 4 * 3^(w-1))

Where:
- m = Number of rows
- n = Number of columns
- w = Length of the word

Each cell can be a starting point. After the first move,
we have at most 3 choices because we cannot revisit the
previous cell.

Space Complexity:
O(w) for the recursion stack and visited set.

Pattern:
DFS + Backtracking / Grid Traversal
"""

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # Dimensions of the board
        m = len(board)
        n = len(board[0])
        w = len(word)

        path = set()

        def dfs(ind, r, c):
            # Base case: entire word is found
            if ind == w:
                return True

            # Check boundaries
            if r < 0 or r >= m or c < 0 or c >= n:
                return False

            # Check character and visited status
            if board[r][c] != word[ind] or (r, c) in path:
                return False

            # Mark current cell as visited
            path.add((r, c))

            # Explore all four directions
            res = (
                dfs(ind + 1, r - 1, c) or  # Top
                dfs(ind + 1, r + 1, c) or  # Bottom
                dfs(ind + 1, r, c - 1) or  # Left
                dfs(ind + 1, r, c + 1)    # Right
            )

            # Backtrack: unmark current cell
            path.remove((r, c))

            return res

        # Start DFS from every cell
        for r in range(m):
            for c in range(n):
                if dfs(0, r, c):
                    return True

        return False
