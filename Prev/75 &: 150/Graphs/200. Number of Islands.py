"""
Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.
An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.
You may assume all four edges of the grid are all surrounded by water.

Example 1:
Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1

Example 2:
Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
"""
from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        R, C = len(grid), len(grid[0])
        dir = [
            [1, 0],
            [0, 1],
            [-1, 0],
            [0, -1]
        ]

        # dfs
        def dfs(r, c):
            # validity check
            if (
                min(r, c) < 0 or
                r >= R or 
                c >= C or
                grid[r][c] == "0" 
            ):
                return
            
            grid[r][c] = "0"
            for dr, dc, in dir:
                dfs(dr + r, dc + c)

        # the loop
        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1":
                    dfs(r, c) 
                    res += 1
        return res




        

