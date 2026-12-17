"""
Example 1:

Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:

Input: s = "cbbd"
Output: "bb"
"""

class Solution:
    # On^2 & On^2 
    def longestPalindromeBF1(self, s: str) -> str:
        longest = ""
        for i in range(len(s)):
            newS = ''
            for j in range(i, len(s)):
                newS += s[j]
                if newS == newS[::-1]:
                    longest = max(longest, newS, key=len)
        return longest
    
    # On^3 & O1
    def longestPalindromeBF2(self, s: str) -> str:
        res, resLen = '', 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                l, r = i, j
                while r > l and s[l] == s[r]:
                    l += 1
                    r -= 1
                if l >= r and resLen < (j - i + 1):
                    res = s[i : j + 1]
                    resLen = j - i + 1
        return res


class SolutionTP:
    def longestPalindromeTP(self, s: str) -> str:
        res = ''
        for i in range(len(s)):
            oddS = self.findPalindrome(i, i, s)
            evenS = self.findPalindrome(i, i + 1, s)
            res = max(res, oddS, evenS, key=len)
        
        return res
    
    def findPalindrome(self, l: int, r: int, s) -> str:
        resIdx, resLen = 0, 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if resLen < r - l + 1:
                resIdx = l
                resLen = r - l + 1
            l -= 1
            r += 1
        return s[resIdx : resIdx + resLen]

class SolutionDP:
    def longestPalindromeDP(self, s: str) -> str:
        resIdx, resLen = 0, 0
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        
        for i in range(n - 1, - 1, - 1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or dp[i+1][j-1]):
                    dp[i][j] = True
                    if resLen < j - i + 1:
                        resIdx = i
                        resLen = j - i + 1
        
        return s[resIdx : resIdx + resLen]
