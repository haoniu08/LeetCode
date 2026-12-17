"""
Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.

Example 1:

Input: nums = [1,2,3,4]
Output: [24,12,8,6]

Example 2:

Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
"""

from typing import List
import math

class Solution:
    # Time limit exeeded
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = []
        
        for num in nums: 
            newList = nums[:]
            newList.remove(num)
            prod = math.prod(newList)
            res.append(prod)
        
        return res

    # Time limit exeeded again
    def productExceptSelf2(self, nums: List[int]) -> List[int]:

        res = []

        # left prod * right?
        for i in range(len(nums)):
            leftLength = 1
            rightLength = 1
            leftProd = 1
            rightProd = 1

            while (i - leftLength) > -1:
                leftProd *= nums[i - leftLength]
                leftLength +=1

            while (i + rightLength) < len(nums):
                rightProd *= nums[i + rightLength]
                rightLength += 1
            
            res.append(leftProd * rightProd)
        
        return res

    def productExceptSelf3(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        prefix = 1
        suffix = 1

        for i in range(len(nums)):
            res[i] *= prefix
            prefix *= nums[i]

        for i in range(len(nums) - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        
        return res