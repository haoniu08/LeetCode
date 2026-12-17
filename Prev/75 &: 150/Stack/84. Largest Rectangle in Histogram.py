"""
Given an array of integers heights representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram.

Example 1:
Input: heights = [2,1,5,6,2,3]
Output: 10
Explanation: The above is a histogram where width of each bar is 1.
The largest rectangle is shown in the red area, which has an area = 10 units.

Example 2:
Input: heights = [2,4]
Output: 4
"""
from typing import List

class Solution: 
    def largestRectangleAreaBF(self, heights: List[int]) -> int:
        """
        Outter loop traverses all elements, use height[i] as reference,
        then scan from both sides, to find the first smaller value (-1) than height[i]
        """
        res  = 0

        for i in range(len(heights)):
            left = i
            right = i

            # From l to r, find the first 
            for _ in range(left, -1, -1):
                if heights[left] < heights[i]:
                    break
                left -= 1
            
            for _ in range(right, len(heights)):
                if heights[right] < heights[i]:
                    break
                right += 1
            
            width = right - left - 1
            h = heights[i]
            res = max(res, width * h)

        return res

    def largestRectangleArea2Pointer(self, heights: List[int]) -> int:
        size = len(heights)
        #  Two DPs to save indices
        min_left_index = [0] * size
        min_right_index = [0] * size

        res = 0

        min_left_index[0] = -1
        for i in range(1, size):
            temp = i - 1
            while temp >= 0 and heights[temp] >= heights[i]:
                temp = min_left_index[temp]
            min_left_index[i] = temp
        
        min_right_index[size - 1] = size
        for i in range(size-2, -1, -1):
            temp = i + 1
            while temp < size and heights[temp] >= heights[i]:
                temp = min_right_index[temp]
            min_right_index[i] = temp
        
        for i in range(size):
            area = heights[i] * (min_right_index[i] - min_left_index[i] - 1)
            res = max(area, res)
        
        return res
    
    def largestRectangleAreaStack(self, heights: List[int]) -> int:
        """
        Monotonic stack: top to bottom, large to small (when pushing a small, need to pop a large)
        stack[-1], the 2nd, and the next about to be pushed, together make up height & width

        From left & right side, find the first lower than heights[i]
        heights[i] > stack top
        heights[i] < stack top
        heights[i] == stack top
        """
        heights.insert(0, 0)
        heights.append(0)
        stack = [0]
        res = 0

        for i in range(1, len(heights)):
            if heights[i] > heights[stack[-1]]:
                stack.append(i)
            elif heights[i] == heights[stack[-1]]:
                stack.pop()
                stack.append(i)
            else:
                while stack and heights[i] < heights[stack[-1]]:
                    mid_index = stack[-1]
                    stack.pop()
                    if stack:
                        left_index = stack[-1]
                        right_index = i
                        width = right_index - left_index - 1
                        height = heights[mid_index]
                        res = max(res, height * width)
                stack.append(i)
        
        return res
    
    def largestRectangleAreaStackSimplified(self, heights: List[int]) -> int:
        heights.insert(0, 0)
        heights.append(0)
        stack = [0]
        res = 0

        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                mid_hight = heights[stack[-1]]
                stack.pop()
                if stack:
                    area = (i - stack[-1] - 1) * mid_hight
                    res = max(area, res)
            stack.append(i)
        return res









