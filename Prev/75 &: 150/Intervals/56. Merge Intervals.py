"""
Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, 
and return an array of the non-overlapping intervals that cover all the intervals in the input.

Example 1:
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].

Example 2:
Input: intervals = [[1,4],[4,5]]
Output: [[1,5]]
Explanation: Intervals [1,4] and [4,5] are considered overlapping.
"""
from typing import List

class Solution:
    def mergeWrong(self, intervals: List[List[int]]) -> List[List[int]]:
        # res = []
        # for i in range(1, len(intervals)):
        #     i1 = intervals[i - 1]
        #     i2 = intervals[i]

        #     if i1[1] > i2[0]:
        #         res.append(
        #             [min(i1[0], i2[0]),
        #             max(i1[1], i2[1])]
        #         )                
        #     else:
        #         res.append(i1)

        # correction
        intervals.sort(key=lambda i : i[0])
        res = []

        cur_int = intervals[0]

        for i in range(1, len(intervals)):
            i1 = cur_int
            i2 = intervals[i]
            
            if i1[1] >= i2[0]:
                cur_int = [
                    min(i1[0], i2[0]),
                    max(i1[1], i2[1])
                ]
            else:
                res.append(i1)
                cur_int = i2
        res.append(cur_int)

        return res
    
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i : i[0])
        res = [intervals[0]]

        for start, end in intervals:
            lastEnd = res[-1][1]

            if start <= lastEnd:
                res[-1][1] = max(end, lastEnd)
            else:
                res.append([start, end])
        return res
            
    