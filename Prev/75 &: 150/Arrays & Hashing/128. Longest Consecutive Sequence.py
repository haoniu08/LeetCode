"""
Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.

Example 1:

Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.

Example 2:

Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
"""

from typing import List

nums = [9,1,4,7,3,-1,0,5,8,-1,6]

nums.sort()

print(max(nums))

class Solution:
    # Wrong 1
    def longestConsecutive(self, nums: List[int]) -> int:

        if (len(nums)) < 2:
            return len(nums)
        
        nums.sort()

        res = []

        for i in range(len(nums) - 1):
            if nums[i] == nums[i+1]:
                continue

            if nums[i] == nums[i+1] - 1:
                res.append(nums)

        return len(res) + 1
    
    def longestConsecutive2(self, nums: List[int]) -> int:

        if len(nums) < 2:
            return len(nums)
        

        nums.sort()

        res = []

        counter = 1

        for i in range(len(nums) - 1):
            if nums[i] == nums[i+1]:
                continue
            
            if nums[i] == nums[i+1] - 1:
                counter += 1
            else:
                res.append(counter)
                counter = 1
        
        res.append(counter)

        return max(res)
    
    def longestConsecutive(self, nums: List[int]) -> int:

        numSet = set(nums)

        longest = 0

        for num in numSet:
            if (num - 1) not in numSet:
                length = 0
                while (num + length) in numSet:
                    length += 1
                longest = max(length, longest)
        
        return longest

