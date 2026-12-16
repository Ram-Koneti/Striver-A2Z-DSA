"""
Problem:
M-Coloring Problem

Source:
GeeksforGeeks

Link:
https://www.geeksforgeeks.org/problems/m-coloring-problem-1587115620/1

Approach:
Use Backtracking to check whether the graph can be colored
using at most M colors such that no two adjacent vertices
have the same color.

First, build an adjacency list from the given edges.

Maintain a color array:
- 0 means the vertex is not yet colored.
- 1 to M represent the assigned colors.

Helper Function:
possible(node, col):
Checks whether assigning color col to the current node
conflicts with any of its adjacent vertices.

DFS:
1. Start coloring vertices from node 0.
2. Try every available color from 1 to M.
3. If a color is valid, assign it to the current node.
4. Recursively color the next node.
5. If recursion fails, backtrack by resetting the color to 0.

Base Case:
When node == V, all vertices are successfully colored.
Return True.

Time Complexity:
O(M^V + E) 

Where:
- V = Number of vertices
- E = Number of edges
- M = Number of available colors

Space Complexity:
O(V + E) for the adjacency list, color array,
and recursion stack.

Pattern:
Backtracking / Graph Coloring
"""

class Solution:
    def graphColoring(self, v, edges, m):
        # Build adjacency list
        graph = [[] for _ in range(v)]

        for u, w in edges:
            graph[u].append(w)
            graph[w].append(u)

        color = [0] * v

        # Check whether assigning a color is possible
        def possible(node, col):
            for ne in graph[node]:
                if color[ne] == col:
                    return False
            return True

        def dfs(node):
            # Base case: all vertices are colored
            if node == v:
                return True

            # Try all available colors
            for col in range(1, m + 1):

                if possible(node, col):
                    # Assign color
                    color[node] = col

                    # Recursively color the next vertex
                    if dfs(node + 1):
                        return True

                    # Backtrack
                    color[node] = 0

            return False

        return dfs(0)
