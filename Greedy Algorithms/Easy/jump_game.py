"""
Problem: 55. Jump Game

Source: LeetCode
Link: https://leetcode.com/problems/jump-game/

Approach:
Greedy

Maintain the farthest reachable index.
For every index, check whether it is reachable.

If the current index is reachable,
update the farthest reachable position.

If the current index is beyond the farthest
reachable position, return False.

If the last index is reachable, return True.

Time Complexity: O(n)
Space Complexity: O(1)

Pattern:
Greedy
"""

class Solution:
    def canJump(self, nums: List[int]) -> bool:

        max_reach = 0

        for i in range(len(nums)):

            if i > max_reach:
                return False

            max_reach = max(max_reach, i + nums[i])

        return True
