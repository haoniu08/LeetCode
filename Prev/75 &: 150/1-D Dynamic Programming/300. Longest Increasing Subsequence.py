"""
Example 1:
Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101], therefore the length is 4.

Example 2:
Input: nums = [0,1,0,3,2,3]
Output: 4

Example 3:
Input: nums = [7,7,7,7,7,7,7]
Output: 1
"""
from typing import List
from bisect import bisect_left
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = []
        dp.append(nums[0])

        LIS = 1
        for i in range(1, len(nums)):
            if dp[-1] < nums[i]: 
                dp.append(nums[i])
                LIS += 1
                continue

            idx = bisect_left(dp, nums[i])
            dp[idx] = nums[i] 

        return LIS
    
    def lengthOfLISBisect(self, nums: List[int]) -> int:
        if not nums:
            return 0
        dp = [nums[0]]
        res = 1

        for i in range(len(nums)):
            if dp[-1] < nums[i]:
                dp.append(nums[i])
                res += 1
                continue

            idx = bisect_left(dp, nums[i])
            dp[idx] = nums[i]
        
        return res
    def lenOfLisBinarySearch(self, nums: List[int]) -> int:
        if not nums:
            return 0
        def bSearch(dp, target) -> int:
            left, right  = 0, len(dp) - 1
            while left <= right:
                mid = (left + right) // 2
                if dp[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return left
        
        dp = [nums[0]]
        res = 1
        for i in range(1, len(nums)):
            if dp[-1] < nums[i]:
                dp.append(nums[i])
                res += 1
            else:
                idx = bSearch(dp, nums[i])
                dp[idx] = nums[i]
        return res