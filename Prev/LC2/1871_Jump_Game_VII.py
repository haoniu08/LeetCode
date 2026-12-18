class Solution:
    def canReachDFS(self, s: str, minJump: int, maxJump: int) -> bool:
        """
        BF - DFS
        time    O(n * m)
        space   O(n)
        """
        n = len(s)
        dp = [None] * n
        dp[-1] = True
        
        def dfs(i):
            if dp[i] is not None:
                return dp[i]
            dp[i] = False
            for j in range(i + minJump, min(n, i + maxJump + 1)):
                if s[j] == "0" and dfs(j):
                    dp[i] = True
                    break
            return dp[i]
        
        if s[-1] == "1":
            return False
        return dfs(0)
            