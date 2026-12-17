"""
Given an m x n board of characters and a list of strings words, return all words on the board.
Each word must be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally 
or vertically neighboring. The same letter cell may not be used more than once in a word.

Example 1:
Input: board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]

Example 2:
Input: board = [["a","b"],["c","d"]], words = ["abcb"]
Output: []
"""
from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str):
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.children["*"] = word
        
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()

        for w in words:
            trie.addWord(w)

        res, visit = set(), set()
        R, C = len(board), len(board[0])

        def dfs(r, c, node):
            if (
                min(r, c) < 0 or
                r >= R or c >= C or
                (r, c) in visit or
                board[r][c] not in node.children
            ):
                return
            
            visit.add((r, c))
            node = node.children[board[r][c]]
            if "*" in node.children:
                res.add(node.children["*"])
            
            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                dfs(dr + r, dc + c, node)
            # dfs(r + 1, c, node)
            # dfs(r - 1, c, node)
            # dfs(r, c + 1, node)
            # dfs(r, c - 1, node)
            
            visit.remove((r, c))

        for r in range(R):
            for c in range(C):
                dfs(r, c, trie.root)

        return list(res)
        
        