"""
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.

 

Example 1:

Input: nums = [1,2,3,1]

Output: true

Explanation:

The element 1 occurs at the indices 0 and 3.

Example 2:

Input: nums = [1,2,3,4]

Output: false

Explanation:

All elements are distinct.

Example 3:

Input: nums = [1,1,1,3,3,4,3,2,4,2]

Output: true

"""
from typing import List

class Solution:
    def containsDuplicate1(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            if nums[i] in nums[i+1:]:
                return True
        return False
    
    # def containsDuplicate2(self, nums: List[int]) -> bool:
    #     return len(nums) != len(set(nums))
    #
    # def containsDuplicate3(self, nums: List[int]) -> bool:
    #     nums.sort()
    #     for i in range(len(nums)-1):
    #         if nums[i] == nums[i+1]:
    #             return True
    #     return False
    #
    # def containsDuplicate4(self, nums: List[int]) -> bool:
    #     seen = set()
    #     for num in nums:
    #         if num in seen:
    #             return True
    #         seen.add(num)
    #     return False


    def main(self) -> None:
        solution = Solution()
        test_cases = [
            ([1,2,3,1], True),
            ([1,2,3,4], False),
            ([1,1,1,3,3,4,3,2,4,2], True),
        ]
        for nums, check in test_cases:
            assert solution.containsDuplicate1(nums) == check

            if solution.containsDuplicate1(nums) == check:
                print(f'Test passed. nums: {nums}')
            else:
                print(f'Test failed. nums: {nums}')

Solution().main()



    