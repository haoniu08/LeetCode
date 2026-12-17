# from typing import List

# class Solution:
#     def minCostToConnectServers(self, x: List[int], y: List[int]) -> int:
#         def find(parent: List[int], i: int) -> int:
#             if parent[i] != i:
#                 parent[i] = find(parent, parent[i])
#             return parent[i]
        
#         def union(parent: List[int], rank: List[int], x: int, y: int) -> None:
#             xroot = find(parent, x)
#             yroot = find(parent, y)
#             if rank[xroot] < rank[yroot]:
#                 parent[xroot] = yroot
#             elif rank[xroot] > rank[yroot]:
#                 parent[yroot] = xroot
#             else:
#                 parent[yroot] = xroot
#                 rank[xroot] += 1

#         n = len(x)
#         edges = []
#         for i in range(n):
#             for j in range(i + 1, n):
#                 # Weight is minimum of x-coordinate difference or y-coordinate difference
#                 weight = min(abs(x[i] - x[j]), abs(y[i] - y[j]))
#                 edges.append((weight, i, j))
        
#         edges.sort()
#         parent = list(range(n))
#         rank = [0] * n
#         total_cost = 0
#         edges_used = 0
        
#         for weight, u, v in edges:
#             if edges_used == n - 1:  # We have our MST
#                 break
                
#             if find(parent, u) != find(parent, v):
#                 total_cost += weight
#                 edges_used += 1
#                 union(parent, rank, u, v)
        
#         return total_cost

from typing import List

class UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))
        self.rank = [0] * size
    
    def find(self, i: int) -> int:
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]
    
    def union(self, x: int, y: int) -> None:
        xroot = self.find(x)
        yroot = self.find(y)
        if self.rank[xroot] < self.rank[yroot]:
            self.parent[xroot] = yroot
        elif self.rank[xroot] > self.rank[yroot]:
            self.parent[yroot] = xroot
        else:
            self.parent[yroot] = xroot
            self.rank[xroot] += 1

class Solution:
    def minCostToConnectServers(self, x: List[int], y: List[int]) -> int:
        n = len(x)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                weight = min(abs(x[i] - x[j]), abs(y[i] - y[j]))
                edges.append((weight, i, j))
        
        edges.sort()
        uf = UnionFind(n)
        total_cost = 0
        edges_used = 0
        
        for weight, u, v in edges:
            if edges_used == n - 1:
                break
                
            if uf.find(u) != uf.find(v):
                total_cost += weight
                edges_used += 1
                uf.union(u, v)
        
        return total_cost

# Test the solution
def test():
    sol = Solution()
    
    # Test case 1: Original example
    x1 = [2, 4, 8]
    y1 = [6, 10, 9]
    print(f"Test 1 result: {sol.minCostToConnectServers(x1, y1)}")  # Should print 3
    
    # Test case 2: Horizontal line (all y same)
    x2 = [1, 2, 3, 4]
    y2 = [0, 0, 0, 0]
    print(f"Test 2 result: {sol.minCostToConnectServers(x2, y2)}")  # Should print 0
    
    # Test case 3: Vertical line (all x same)
    x3 = [0, 0, 0, 0]
    y3 = [1, 2, 3, 4]
    print(f"Test 3 result: {sol.minCostToConnectServers(x3, y3)}")  # Should print 0
    
    # Test case 4: Diagonal line
    x4 = [1, 2, 3, 4]
    y4 = [1, 2, 3, 4]
    print(f"Test 4 result: {sol.minCostToConnectServers(x4, y4)}")  # Should print 3

    x5 = [1, 3, 6, 7]
    y5 = [2, 5, 8, 9]
    print(f"Test 5 result: {sol.minCostToConnectServers(x5, y5)}")  # Should print 6

    x6 = [1, 3, 6, 7]
    y6 = [2, 5, 7, 9]
    print(f"Test 6 result: {sol.minCostToConnectServers(x6, y6)}")  # Should print 5

if __name__ == "__main__":
    test()