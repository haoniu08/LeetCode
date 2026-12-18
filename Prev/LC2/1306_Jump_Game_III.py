from collections import deque

class Solution:
    def canReachDFS(self, arr: list[int], start: int) -> bool:
        """
        BF - DFS
        Time    O(N^2)  ❌  O(N)   
        Space   O(N)   
        """
        visited = set()
        def dfs(i):
            if i < 0 or i >= len(arr) or i in visited:
                return False
            if arr[i] == 0:
                return True
            visited.add(i)
            return dfs(i + arr[i]) or dfs(i - arr[i])
        return dfs(start)
    
    def canReachDFS_inPlace(self, arr: list[int], start: int) -> bool:
        """
        dfs - in place
        time    O(n)
        space   O(1)
        """
        def dfs(i):
            if i < 0 or i >= len(arr) or arr[i] < 0:
                return False
            if arr[i] == 0:
                return True
            jump = arr[i]
            arr[i] = -1
            return dfs(i + jump) or dfs(i - jump)
        return dfs(start)
    
    def canReachBFS(self, arr: list[int], start: int) -> bool:
        """
        bfs
        time    O(n)
        space   O(n)
        """
        q = deque([start])
        visited = set()
        while q:
            i = q.popleft()                
            if arr[i] == 0:
                return True
            if i in visited:
                continue
            visited.add(i)
            for next_i in [i + arr[i], i - arr[i]]:
                if 0 <= next_i < len(arr):
                    q.append(next_i)
        return False
    
    def canReachBFS_inPlace(self, arr: list[int], start: int) -> bool:
        """
        bfs - in place
        time    O(n)
        space   O(1)
        """
        q = deque([start])
        while q:
            i = q.popleft()
            if arr[i] == 0:
                return True
            if arr[i] == -1:
                continue
            jump = arr[i]
            arr[i] = -1
            for next_i in [jump + i, i - jump]:
                if 0 <= next_i < len(arr):
                    q.append(next_i)
        return False

            
            
        
