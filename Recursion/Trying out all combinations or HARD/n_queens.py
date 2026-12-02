"""
Problem:
51. N-Queens

Source:
LeetCode

Link:
https://leetcode.com/problems/n-queens/

Approach:
Use backtracking to place N queens on an N x N chessboard
such that no two queens attack each other.

Place exactly one queen in each row.

For every row:
1. Try placing a queen in each column.
2. Check whether the column and both diagonals are safe.
3. If safe, place the queen and recursively process
   the next row.
4. Backtrack by removing the queen.

Use three sets to track occupied positions:
- cols: Columns containing queens.
- posDiag: Positive diagonals (row + col).
- negDiag: Negative diagonals (row - col).

Base Case:
When row == n, all queens are successfully placed.
Convert the board into a string representation and
add it to the result.

Time Complexity:
O(N!)

Space Complexity:
O(N^2) for the board and O(N) for recursion and sets,
excluding the output.

Pattern:
Backtracking / Constraint Checking
"""

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        board = [["."] * n for _ in range(n)]

        cols = set()
        posDiag = set()  # row + col
        negDiag = set()  # row - col

        def backtrack(row):
            # Base case: all queens are placed
            if row == n:
                res.append(["".join(r) for r in board])
                return

            # Try placing queen in every column
            for col in range(n):

                # Check whether the position is safe
                if (col in cols or
                    (row + col) in posDiag or
                    (row - col) in negDiag):
                    continue

                # Place queen
                board[row][col] = "Q"
                cols.add(col)
                posDiag.add(row + col)
                negDiag.add(row - col)

                # Move to the next row
                backtrack(row + 1)

                # Backtrack: remove queen
                board[row][col] = "."
                cols.remove(col)
                posDiag.remove(row + col)
                negDiag.remove(row - col)

        backtrack(0)

        return res
