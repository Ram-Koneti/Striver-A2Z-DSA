"""
Problem: Shortest Job First (SJF) CPU Scheduling

Source: GeeksforGeeks
Link: https://www.geeksforgeeks.org/problems/shortest-job-first/1

Approach:
Greedy + Sorting

Sort the burst times in ascending order.
Execute shorter jobs first.

Calculate the waiting time for each process
and return the average waiting time.

Time Complexity: O(n log n)
Space Complexity: O(1) auxiliary space

Pattern:
Greedy + Sorting
"""

class Solution:
    def solve(self, bt):
        bt.sort()

        waiting_time = 0
        total_waiting_time = 0

        for time in bt:
            total_waiting_time += waiting_time
            waiting_time += time

        return total_waiting_time // len(bt)
