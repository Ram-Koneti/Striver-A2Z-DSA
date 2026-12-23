"""
Problem: 455. Assign Cookies

Source: LeetCode
Link: https://leetcode.com/problems/assign-cookies/

Approach:
Greedy + Sorting + Two Pointers

Sort both arrays in ascending order.
Use two pointers to match the smallest cookie
with the least greedy child.

If the cookie satisfies the child, move to the
next child. Always move to the next cookie.

Time Complexity: O(n log n + m log m)
Space Complexity: O(n + m) - Python sorting

Pattern:
Greedy + Two Pointers
"""

class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:

        g.sort()
        s.sort()

        i = j = 0

        while i < len(g) and j < len(s):

            if s[j] >= g[i]:
                i += 1

            j += 1

        return i
