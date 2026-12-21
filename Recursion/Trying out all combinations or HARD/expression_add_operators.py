"""
Problem:
282. Expression Add Operators

Source:
LeetCode

Link:
https://leetcode.com/problems/expression-add-operators/

Approach:
Use Backtracking to generate all possible expressions
by inserting +, -, and * between digits.

At every index:
1. Try forming numbers using the remaining digits.
2. Do not allow numbers with leading zeros.
3. For the first number, start the expression without an operator.
4. For every subsequent number, try:
   - Addition (+)
   - Subtraction (-)
   - Multiplication (*)

Maintain four variables:
- ind: Current index in the input string.
- path: Expression formed so far.
- ans: Current evaluated result.
- prev: Previous operand, used to handle multiplication precedence.

Multiplication Trick:
For multiplication, remove the previous operand from
the current result and add its multiplied value.

This correctly handles operator precedence.

Base Case:
When all digits are used:
If ans == target, add the expression to the result.

Time Complexity:
O(4^n * n)

Space Complexity:
O(n) for the recursion stack and expression construction,
excluding the output.

Pattern:
Backtracking / Expression Building
"""

class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:

        res = []
        n = len(num)

        def dfs(ind, path, ans, prev):

            # We used all digits
            if ind == n:
                if ans == target:
                    res.append(path)
                return

            curr = 0

            # Try every possible number starting at ind
            for i in range(ind, n):

                # No leading zero
                if i > ind and num[ind] == "0":
                    break

                curr = curr * 10 + int(num[i])
                curr_str = num[ind:i + 1]

                # First number
                if ind == 0:
                    dfs(i + 1, curr_str, curr, curr)

                else:
                    # Addition
                    dfs(
                        i + 1,
                        path + "+" + curr_str,
                        ans + curr,
                        curr
                    )

                    # Subtraction
                    dfs(
                        i + 1,
                        path + "-" + curr_str,
                        ans - curr,
                        -curr
                    )

                    # Multiplication
                    dfs(
                        i + 1,
                        path + "*" + curr_str,
                        ans - prev + prev * curr,
                        prev * curr
                    )

        dfs(0, "", 0, 0)

        return res
