"""
Example 1:

Input: s = "Hello"
Output: "hello"
Example 2:

Input: s = "here"
Output: "here"
Example 3:

Input: s = "LOVELY"
Output: "lovely"
"""

class Solution:
    def toLowerCase(self, s: str) -> str:
        result = []

        for char in s:
            if "A" <= char <= "Z":
                result.append(chr(ord(char) + 32))
            else:
                result.append(char)
        return ''.join(result)