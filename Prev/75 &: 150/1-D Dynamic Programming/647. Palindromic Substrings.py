"""
Given a string s, return the number of palindromic substrings in it.

A string is a palindrome when it reads the same backward as forward.

A substring is a contiguous sequence of characters within the string.

Example 1:
Input: s = "abc"
Output: 3
Explanation: Three palindromic strings: "a", "b", "c".

Example 2:
Input: s = "aaa"
Output: 6
Explanation: Six palindromic strings: "a", "a", "a", "aa", "aa", "aaa".
"""

class Solution:
    def countSubstrings(self, s: str) -> str:
        res = 0
        for i in range(len(s)):
            res += self.checkSubstring(i, i, s)
            res += self.checkSubstring(i, i + 1, s)
        res += len(s)
        return res
        
    
    def checkSubstring(self, l: int, r: int, s: str) -> int: 
        resIdx, resLen, res = 0, 0, 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
            res += 1
            if resLen < r - l + 1:
                resIdx = l
                resLen = r - l + 1
            l -= 1
            r += 1
        
        return res

class Solution:
    def CountSubstringsDP(self, s: str):
        n, res = len(s), 0

        dp = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or dp[i+1][j-1]):
                    dp[i][j] = True
                    res += 1
        return res


