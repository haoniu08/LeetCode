"""
Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

Example 1:
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.

Example 2:
Input: height = [4,2,0,3,2,5]
Output: 9
"""

from typing import List

def trap(height: List[int]) -> int:
        # two pointers again
    maxLeft = [0] * len(height)
    maxRight = [0] * len(height)
    ml = height[0]
    mr = height[len(height) - 1]
    res = 0

    for i in range(len(height)):
        # ml = height[i - 1]
        maxLeft[i] = max(ml, height[i])
        ml = maxLeft[i] 
    for i in range(len(height) - 1, -1, -1): 
        maxRight[i] = max[mr, height[i]]
        mr = maxRight[i]
    
    for i in range(len(height)):
        res += min(maxLeft[i], maxRight[i]) - height[i]
        
    
    return res
                 
             


test = [0,1,0,2,1,0,1,3,2,1,2,1]
trap(test)