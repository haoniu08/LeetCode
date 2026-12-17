from typing import List

class Solution:
    # Solution 1: Two Pointers
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        for j in range(len(nums)):
            if nums[j] != val:
                nums[i] = nums[j]
                i += 1
        return i
    
    # Solution 2: Use built-in remove() method
    def removeElement(self, nums: List[int], val: int) -> int:
        while val in nums:
            nums.remove(val)
        return len(nums)
    

# Java Solution
# public class Solution {
#     public int removeElement(int[] nums, int val) {
#         int i = 0;
#         for (int j = 0; j < nums.length; j++) {
#             if (nums[j] != val) {
#                 nums[i] = nums[j];
#                 i++;
#             }
#         }
#         return i;
#     }
# }

