"""
Problem:
37. Sudoku Solver

Source:
LeetCode

Link:
https://leetcode.com/problems/sudoku-solver/

Approach:
Use DFS + Backtracking to solve the Sudoku puzzle.

The board is a 9 x 9 grid.
Each empty cell is represented by ".".

For every empty cell:
1. Try placing digits from "1" to "9".
2. Check whether the digit is valid in:
   - Current row
   - Current column
   - Current 3 x 3 box
3. If valid, place the digit.
4. Recursively solve the remaining board.
5. If the recursive call fails, reset the cell to ".".

Helper Function:
isValid(row, col, ch):
Checks whether the digit can be placed without
violating Sudoku rules.

Base Case:
When there are no empty cells left, the Sudoku is solved.
Return True.

Time Complexity:
O(9^(E)), where E is the number of empty cells.
This is the theoretical upper bound.

Space Complexity:
O(E) for the recursion stack.

Pattern:
Backtracking / Constraint Checking
"""

class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:

        def isValid(row, col, ch):
            for i in range(9):

                # Check current row
                if board[row][i] == ch:
                    return False

                # Check current column
                if board[i][col] == ch:
                    return False

                # Check current 3 x 3 box
                boxRow = 3 * (row // 3) + i // 3
                boxCol = 3 * (col // 3) + i % 3

                if board[boxRow][boxCol] == ch:
                    return False

            return True

        def backtrack():
            # Find an empty cell
            for row in range(9):
                for col in range(9):

                    if board[row][col] == ".":

                        # Try digits from 1 to 9
                        for ch in "123456789":

                            if isValid(row, col, ch):

                                # Place digit
                                board[row][col] = ch

                                # Solve remaining board
                                if backtrack():
                                    return True

                                # Backtrack
                                board[row][col] = "."

                        # No valid digit found
                        return False

            # No empty cells left
            return True

        backtrack()
