class Solution:
    
    def canJumpGreedy(self, nums: list[int]) -> bool:
        """
        Greedy Algorithm
        Time:    O(n)
        Space:   O(1)
        """
        goal = len(nums) - 1
        for i in range(len(nums) - 2, - 1, -1):
            if nums[i] + i >= goal:
                goal = i
        return goal == 0
    
    def canJumpDFS(self, nums: list[int]) -> bool:
        """
        DFS
        Time:   O(N^2)  ❌  O(N!)
        Space:  O(1)    ❌  O(N)
        """
        def dfs(i):
            if i == len(nums) - 1:
                return True
            # prevents - out of bounds
            end = min(len(nums) - 1, nums[i] + i)
            for j in range(i + 1, end + 1):
                if dfs(j):
                    return True
            return False
        return dfs(0)
    
    def canJumpDP_BU(self, nums: list[int]) -> bool:
        """
        DP - bottom up
        Time:   O(N^2)
        Space:  O(1)    ❌  O(N)
        """
        n = len(nums)
        dp =  [False] * n
        dp[-1] = True
        for i in range(n - 2, -1, -1):
            # prevents - out of bounds
            end = min(n, i + nums[i] + 1)
            for j in range(i + 1, end):
                if dp[j]:
                    dp[i] = True
                    break
        return dp[0]
        



    

    