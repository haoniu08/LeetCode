"""
ABC creates random clips made up of lowercase English letters.
A clip is called "smooth" if the difference between any two letters next to each other is not bigger than a number called diff.

The difference between two letters, x and y, is how far apart they are in the alphabet. 
For example, the difference between 'a' and 'z' is 25, and between 'f' and 'c' is 3.
i.e. If diff = 3, then the clip "ac" is smooth because the difference between 'a' and 'c' is 2, which is less than or equal to 3. 
However, the clip "az" is not smooth because the difference between 'a' and 'z' is 25, which is greater than 3.
You are given two numbers: clipLength (the number of letters in the clip) and diff (the maximum allowed difference between two letters next to each other).
Your job is to find how many smooth clips of length clipLength can be made. Since the number could be very large, give the answer as the result modulo 10^9 + 7.

Function Description
Complete the function countBalancedClips in the editor.
countBalancedClips has the following parameters:
1. int clipLength: the length of the clips
2. int diff: the maximum allowed difference between adjacent characters

Returns
int: the total number of balanced clips of the given clipLength, modulo (10^9 + 7)

Example 1:
Input:  clipLength = 2, diff = 3
Output: 170 

Explanation:

Consider the following strings of length 2:

Produced Word	Is Balanced?	Remarks
"ad"	Yes	Difference between 'a' and 'd' is 3 i.e ≤ 3
"za"	No	Difference between 'z' and 'a' is 25 i.e > 3
"zx"	Yes	Difference between 'z' and 'x' is 2 i.e ≤ 3
"rk"	No	Difference between 'r' and 'k' is 7 i.e > 3
"yy"	Yes	Difference between 'y' and 'y' is 0

Other examples of smooth clips for diff = 3 include: "ab", "ac", "df", "zr", and "op".
The total number of smooth clips of length 2 for diff = 3 is 170. So, the answer is 170.
"""

class Solution:
  def countBalancedClips(self, clipLength: int, diff: int) -> int:
    MOD = 10**9 + 7
    dp = [[0] * 26 for _ in range(clipLength + 1)]
    for i in range(26):
      dp[1][i] = 1
    for i in range(2, clipLength + 1):
      for j in range(26):
        for k in range(26):
          if abs(j - k) <= diff:
            dp[i][j] = (dp[i][j] + dp[i - 1][k]) % MOD
    return sum(dp[clipLength])

# Test the solution

# def test():
#     def test_case(clipLength, diff, expected):
#         sol = Solution()
#         result = sol.countBalancedClips(clipLength, diff)
#         assert result == expected, f"For clipLength = {clipLength}, diff = {diff}, expected {expected} but got {result}"
#         print(f"Test passed for clipLength = {clipLength}, diff = {diff}")

#     # Test case 1: Example in the prompt
#     test_case(2, 3, 170)

#     # Test case 2: Smallest possible clipLength
#     test_case(1, 1, 26)
    
#     # Test case 3: Smallest possible diff
#     test_case(2, 1, 676)

def test():

    sol = Solution()

    # Test case 1: Original example
    clipLength1 = 2
    diff1 = 3
    print(f"Test 1 result: {sol.countBalancedClips(clipLength1, diff1)}")  # Should print 170
    
    # Test case 2: Clip length of 1, all single letters are smooth
    clipLength2 = 1
    diff2 = 5
    print(f"Test 2 result: {sol.countBalancedClips(clipLength2, diff2)}")  # Should print 26 (since there are 26 letters in the alphabet)
    
    # Test case 3: Max diff (25), any pair of letters is smooth
    clipLength3 = 2
    diff3 = 25
    print(f"Test 3 result: {sol.countBalancedClips(clipLength3, diff3)}")  # Should print 26 * 26 = 676 (since all pairs of letters are valid)
    
    # Test case 4: Minimum diff (0), only identical letters are smooth
    clipLength4 = 2
    diff4 = 0
    print(f"Test 4 result: {sol.countBalancedClips(clipLength4, diff4)}")  # Should print 26 (only pairs like "aa", "bb", ..., "zz")
    
    # Test case 5: Large clip length with moderate diff
    clipLength5 = 5
    diff5 = 2
    print(f"Test 5 result: {sol.countBalancedClips(clipLength5, diff5)}")  # Should print a large number
    
    # Test case 6: Edge case, clip length of 1 and diff of 0
    clipLength6 = 1
    diff6 = 0
    print(f"Test 6 result: {sol.countBalancedClips(clipLength6, diff6)}")  # Should print 26 (single letters are valid on their own)


if __name__ == "__main__":
    test()