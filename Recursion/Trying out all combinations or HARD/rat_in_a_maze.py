"""
Problem:
Rat in a Maze

Source:
GeeksforGeeks

Link:
https://www.geeksforgeeks.org/problems/rat-in-a-maze-problem/1

Approach:
Use DFS + Backtracking to find all possible paths
from the top-left cell to the bottom-right cell.

The rat can move in four directions:
- D: Down
- L: Left
- R: Right
- U: Up

For every cell:
1. Check whether the position is within boundaries.
2. Check whether the cell is blocked (maze[r][c] == 0).
3. If the destination is reached, add the current path
   to the result.
4. Mark the current cell as visited by changing it to 0.
5. Explore all four directions.
6. Backtrack by restoring the cell to 1.

Base Cases:
1. Out of boundaries: return.
2. Blocked or visited cell: return.
3. Destination reached: store the path.

Start DFS only if the starting cell is open.

Time Complexity:
O(4^(N*N)) in the worst case.

Space Complexity:
O(N*N) for the recursion stack in the worst case,
excluding the output.

Pattern:
DFS + Backtracking / Grid Traversal
"""

class Solution:
    def ratInMaze(self, maze: list[list[int]]) -> list[str]:
        n = len(maze)
        res = []

        # DFS + Backtracking
        def backtrack(r, c, path):
            # Boundary check
            if r < 0 or r >= n or c < 0 or c >= n:
                return

            # Check blocked or visited cell
            if maze[r][c] == 0:
                return

            # Reached destination
            if r == n - 1 and c == n - 1:
                res.append(path)
                return

            # Mark current cell as visited
            maze[r][c] = 0

            # Explore four directions
            backtrack(r + 1, c, path + "D")
            backtrack(r, c - 1, path + "L")
            backtrack(r, c + 1, path + "R")
            backtrack(r - 1, c, path + "U")

            # Backtrack: restore the cell
            maze[r][c] = 1

        # Start only if the source is open
        if maze[0][0] == 1:
            backtrack(0, 0, "")

        return res
