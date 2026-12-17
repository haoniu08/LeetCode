from typing import List

class wordDictionary:
    def __init__(self):
        self.trie = {}
    
    def addWord(self, word: str) -> None:
        cur = self.trie
        for c in word:
            if c not in cur:
                cur[c] = {}
            cur = cur[c]
        cur["*"] = word
    
    def search(self, word: str) -> bool:
        def dfs(j, cur):
            for i in range(j, len(word)):
                c = word[i]
                if c == ".":
                    for child in cur:
                        if child != "*" and dfs(i + 1, cur[child]):
                            return True
                        return False
                else:
                    if c not in cur:
                        return False
                    cur = cur[c]
            return "*" in cur
        
        return dfs(0, self.trie)

class WordSearchMatrix:
    def exit(self, board: List[List[str]], word: str) -> bool:
        R, C = len(board), len(board[0])
        visited = set()

        def dfs(r, c, i):
            if i == len(word):
                return True
            
            if (
                (r, c) in visited or
                min(r, c) < 0 or
                r >= R or
                c >= C or
                word[i] != board[r][c]
            ):
                return False
            
            visited.add((r, c))
            res = (
                dfs(r + 1, c, i + 1) or 
                dfs(r - 1, c, i + 1) or 
                dfs(r, c + 1, i + 1) or 
                dfs(r, c - 1, i + 1)
            )
            visited.remove((r, c))

            return res
        
        for r in range(R):
            for c in range(C):
                if dfs(r, c, 0):
                    return True
        return False