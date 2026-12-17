"""
Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

Example 1:
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

Example 2:
Input: n = 1
Output: ["()"]
"""
from typing import List

# The reason we use dfs is bc it gives us as much combination as possible
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        
        def backTrack(openN, closeN, path):
            if openN == closeN == n:
                res.append(path)
                return
            
            if openN < n:
                backTrack(openN + 1, closeN, "(")
            
            if closeN < openN:
                backTrack(openN, closeN, ")")
            
        
        backTrack(0, 0, "")

        return res
