"""
Problem:
131. Palindrome Partitioning

Source:
LeetCode

Link:
https://leetcode.com/problems/palindrome-partitioning/

Approach:
Use backtracking to explore all possible partitions of the string.

At every index, try all possible substrings starting from
the current index.

1. Check whether the substring is a palindrome.
2. If it is, add it to the current partition.
3. Recursively partition the remaining string.
4. Backtrack by removing the last substring.

Base Case:
When ind reaches the end of the string, the current
partition is complete. Add a copy to the result.

Helper Function:
isPalindrome(l, r) checks whether a substring is a palindrome
using two pointers.

Time Complexity:
O(n * 2^n)

Space Complexity:
O(n) for the recursion stack and current partition,
excluding the output.

Pattern:
Backtracking / Partitioning
"""

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        n = len(s)

        def isPalindrome(l, r):
            while l <= r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def backtrack(ind, curr):
            # Base case
            if ind >= n:
                res.append(curr.copy())
                return

            # Try all possible substrings starting at ind
            for i in range(ind, n):
                if isPalindrome(ind, i):
                    curr.append(s[ind:i + 1])
                    backtrack(i + 1, curr)
                    curr.pop()

        backtrack(0, [])
        return res
