"""
Despite the problem name, the solution itself does not actually 
remove the duplicates from the array, but rather replaces the
duplicates with the next unique number in the array. The function
returns the length of the valid part of the array.
"""

from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 0
        for n in nums:
            if i < 2 or n > nums[i-2]:
                nums[i] = n
                i += 1
        return i
    
    # test
    def test(self):
        nums = [1,1,1,2,2,3,3,3,3,4,4,4,4,4]
        print(self.removeDuplicates(nums))
        print(nums)
    
Solution().test()