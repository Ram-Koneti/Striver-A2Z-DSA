"""
Problem: 860. Lemonade Change

Source: LeetCode
Link: https://leetcode.com/problems/lemonade-change/

Approach:
Greedy

Maintain counts of $5 and $10 bills.

For a $5 bill, accept it.
For a $10 bill, give one $5 as change.
For a $20 bill, prefer one $10 and one $5.
If unavailable, give three $5 bills.

Time Complexity: O(n)
Space Complexity: O(1)

Pattern:
Greedy
"""

class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:

        five = 0
        ten = 0

        for bill in bills:

            if bill == 5:
                five += 1

            elif bill == 10:
                if five == 0:
                    return False

                five -= 1
                ten += 1

            else:
                if ten > 0 and five > 0:
                    ten -= 1
                    five -= 1

                elif five >= 3:
                    five -= 3

                else:
                    return False

        return True
