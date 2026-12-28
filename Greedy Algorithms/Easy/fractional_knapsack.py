"""
Problem: Fractional Knapsack

Source: GeeksforGeeks
Link: https://www.geeksforgeeks.org/problems/fractional-knapsack-1587115620/1

Approach:
Greedy + Sorting

Calculate the value-to-weight ratio for each item.
Sort items in descending order of this ratio.

Pick the highest-value item first.
If the remaining capacity is insufficient,
take a fraction of the item.

Time Complexity: O(n log n)
Space Complexity: O(n)

Pattern:
Greedy + Sorting
"""

class Solution:
    def fractionalKnapsack(self, val, wt, capacity):

        items = []

        for i in range(len(val)):
            ratio = val[i] / wt[i]
            items.append((ratio, val[i], wt[i]))

        items.sort(reverse=True)

        total_value = 0.0

        for ratio, value, weight in items:

            if capacity >= weight:
                total_value += value
                capacity -= weight

            else:
                total_value += ratio * capacity
                break

        return round(total_value, 6)
