"""
Given an integer array nums, find a 
subarray that has the largest product, and return the product.

The test cases are generated so that the answer will fit in a 32-bit integer.

Example 1:
Input: nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.

Example 2:
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.
"""
from typing import List

class Solution:
    def maxProductBF(self, nums: List[int]) -> int:
        res = nums[0]
        for i in range(len(nums)):
            prod = 1
            for j in range(i, len(nums)):
                prod *= nums[j]
                res = max(prod, res)
        
        return res
    
    def maxProductDPWrong(self, nums: List[int]):
        # DP
        if len(nums) == 1:
            return nums[0]
        dp = [1] * len(nums) 
        
        res = nums[0]
        dp[0] = nums[0]
        for i in range(1, len(nums)):
            dp[i] = nums[i] * dp[i-1]
            if nums[i] != 0:
                res = max(res, dp[i])
            else:
                if res < 0:
                    res = max(res, dp[i])
                else:
                    continue
        return res
    
    def maxProductDP(self, nums: List[int]):
        if len(nums) == 1:
            return nums[0]
        maxProd = minProd = res = nums[0]

        for i in range(1, len(nums)):
            if nums[i] < 0:
                maxProd, minProd = minProd, maxProd
            maxProd = max(nums[i] * maxProd, nums[i])
            minProd = min(nums[i] * minProd, nums[i])
            res = max(res, maxProd)
        
        return res
    
    def maxProductKadane(self, nums: List[int]):
        if len(nums) == 1:
            return nums[0]
        
        curMax = curMin = 1
        res = nums[0]

        for num in nums:
            temp = curMax * num
            curMax = max(curMax * num, curMin * num, num)
            curMin = min(temp, curMin * num, num)
            res = max(res, curMax)
        return res
        

def main():
    solution = Solution()
    nums = [2, 3, -2, 4]
    
    result = solution.maxProductDP(nums)

if __name__ == "__main__":
    main()

