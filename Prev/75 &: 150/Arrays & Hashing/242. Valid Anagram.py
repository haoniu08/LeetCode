"""
Given two strings s and t, return true if t is an 
anagram
 of s, and false otherwise.

 

Example 1:

Input: s = "anagram", t = "nagaram"

Output: true

Example 2:

Input: s = "rat", t = "car"

Output: false
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
    
    # what if we don't use the built-in function sorted()?

    def isAnagram2(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_dict = {}
        t_dict = {}

        for i in range(len(s)):
            if s[i] in s_dict:
                s_dict[s[i]] += 1
            else:
                s_dict[s[i]] = 1

        for i in range(len(t)):
            if s[i] in s_dict:
                t_dict[t[i]] += 1
            else:
                t_dict[t[i]] = 1
        
        return s_dict == t_dict
    
    # Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?
    # Counter(s) == Counter(t)