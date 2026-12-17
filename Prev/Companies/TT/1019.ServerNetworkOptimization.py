"""
ABC is growing, and the developers need more servers to keep up with all the new users. They have installed n servers across different locations, 
and each server is placed on a large grid. The jth server is located at the point (x[j], y[j]) on this grid.
The cost of connecting two servers, i and j, is the smaller of the two differences:
The difference between their x coordinates: |x[i] - x[j]|, or
The difference between their y coordinates: |y[i] - y[j]|
Here, |a| means the absolute value of the number a (ignoring any negative signs).

Your task is to find the minimum cost to build a network where all the servers can communicate with each other, either directly or through other servers.

Function Description

Complete the function minCostToConnectServers in the editor.

minCostToConnectServers has the following parameters:
1. int[] x: an array of integers representing the x coordinates of the servers
2. int[] y: an array of integers representing the y coordinates of the servers

Returns
int: the minimum cost to connect all servers

Example 1:
Input:  x = [2, 4, 8], y = [6, 10, 9]
Output: 3 

Explanation:

To connect the servers, here's the strategy:

Connect the first and second servers: The servers are at (2, 6) and (4, 10). The cost is calculated as min(|2 - 4|, |6 - 10|) = 2.
Connect the second and third servers: The servers are at (4, 10) and (8, 9). The cost is min(|4 - 8|, |10 - 9|) = 1.
Connect the first and third servers: The servers are at (2, 6) and (8, 9). The cost is min(|2 - 8|, |6 - 9|) = 3. However, we already have a cheaper way to connect them indirectly through the second server.

So, the optimal way to connect the first and second servers for 2, and then the second and third servers for 1. Thus, the total minimum cost is 2 + 1 = 3.
"""
import heapq
from typing import List

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)
        if rootU != rootV:
            if self.rank[rootU] > self.rank[rootV]:
                self.parent[rootV] = rootU
            elif self.rank[rootU] < self.rank[rootV]:
                self.parent[rootU] = rootV
            else:
                self.parent[rootV] = rootU
                self.rank[rootU] += 1
            return True
        return False
    
class Solution:
    def minCostToConnectServers(self, x: List[int], y: List[int]) -> int:
        n = len(x)
        
        # Create a list of (index, x-coordinate, y-coordinate)
        points = [(i, x[i], y[i]) for i in range(n)]
        
        # Prepare all possible edges
        edges = []
        
        # Consider x and y coordinates separately
        for coord in [1, 2]:  # 1 for x-coordinate, 2 for y-coordinate
            points.sort(key=lambda p: p[coord])
            for i in range(1, n):
                u, ux, uy = points[i - 1]
                v, vx, vy = points[i]
                cost = min(abs(ux - vx), abs(uy - vy))
                edges.append((cost, u, v))
        
        # Sort edges by cost using heap
        heapq.heapify(edges)
        
        # Kruskal's Algorithm with Union-Find to find MST
        uf = UnionFind(n)
        total_cost = 0
        edges_added = 0
        
        while edges and edges_added < n - 1:
            cost, u, v = heapq.heappop(edges)
            if uf.union(u, v):
                total_cost += cost
                edges_added += 1
        
        return total_cost


sol = Solution()
# Example usage:
x = [2, 4, 8]
y = [6, 10, 9]
print(sol.minCostToConnectServers(x, y)) # Output: 3

x2 = [1, 3, 6, 7]
y2 = [2, 5, 8, 9]
print(sol.minCostToConnectServers(x2, y2)) # Output: 5

x3 = [0, 0, 0, 0]
y3 = [1, 2, 3, 4]
print(sol.minCostToConnectServers(x3, y3)) # Output: 3

x4 = [1, 2, 3, 4]
y4 = [0, 0, 0, 0]
print(sol.minCostToConnectServers(x4, y4)) # Output: 3

x5 = [1, 2, 3]
y5 = [1, 2, 3]
print(sol.minCostToConnectServers(x5, y5)) # Output: 2


