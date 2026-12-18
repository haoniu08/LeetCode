"""
You are given a 0-indexed array of integers nums of length n. You are initially positioned at nums[0].
Each element nums[i] represents the maximum length of a forward jump from index i. In other words, if you are at nums[i], you can jump to any nums[i + j] where:

0 <= j <= nums[i] and
i + j < n
Return the minimum number of jumps to reach nums[n - 1]. The test cases are generated such that you can reach nums[n - 1].

Example 1:
Input: nums = [2,3,1,1,4]
Output: 2
Explanation: The minimum number of jumps to reach the last index is 2. Jump 1 step from index 0 to 1, then 3 steps to the last index.

Example 2:
Input: nums = [2,3,0,1,4]
Output: 2
 
Constraints:
1 <= nums.length <= 104
0 <= nums[i] <= 1000
It's guaranteed that you can reach nums[n - 1].
"""

class Solution:
    def jumpDFS(self, nums: list[int]) -> int:
        """
        DFS
        Time:   O(N!)
        Space:  O(N)
        """
        def dfs(i):
            if i == len(nums) - 1:
                return 0
            if nums[i] == 0:
                return float("inf")
            end = min(len(nums) - 1, i + nums[i])
            res = float("inf")
            for j in range(i + 1, end + 1):
                res = min(res, 1 + dfs(j))
            return res
        return dfs(0)
    
    def jumpDP_BU(self, nums: list[int]) -> int:
        """
        DP - BU
        Time:   O(N^2)
        Space:  O(N)
        """
        n = len(nums)
        dp = [1000000] * n
        dp[-1] = 0
        for i in range(n - 2, -1, -1):
            end = min(n, i + nums[i] + 1)
            for j in range(i + 1, end):
                dp[i] = min(dp[i], 1 + dp[j])
        return dp[0]
    
    def jumpGreedy_BFS(self, nums: list[int]) -> int:
        """
        Greedy - BFS
        Time:   O(N)
        Space:  O(1)
        """
        res = 0
        l = r = 0
        while r < len(nums) - 1:
            farthest = 0
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])
            l = r + 1
            r = farthest
            res += 1
        return res

