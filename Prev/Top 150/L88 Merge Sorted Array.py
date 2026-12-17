from typing import List

class Solution:
    # Solution 1: Using built-in sort(Timsort)
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        nums1[m:] = nums2
        nums1.sort()

    # Solution 2: O(m+n) time complexity, Two pointers
    # the idea is to use two pointers to compare the elements in nums1 and nums2
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i = m - 1
        j = n - 1 
        k = m + n - 1

        # The loop cannot be like while i >= 0 or j >= 0
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1

# Java Solution
# public class Solution {
#     public void merge(int[] nums1, int m, int[] nums2, int n) {
#         int i = m - 1;
#         int j = n - 1;
#         int k = m + n - 1;

#         while (j >= 0) {
#             if (i >= 0 && nums1[i] > nums2[j]) {
#                 nums1[k] = nums1[i];
#                 i--;
#             } else {
#                 nums1[k] = nums2[j];
#                 j--;
#             }
#             k--;
#     }

# }

# C# Solution
# public class Solution {
#     public void Merge(int[] nums1, int m, int[] nums2, int n) {
#         int i = m - 1;
#         int j = n - 1;
#         int k = m + n - 1;

#         while (j >= 0) {
#             if (i >= 0 && nums1[i] > nums2[j]) {
#                 nums1[k] = nums1[i];
#                 i--;
#             } else {
#                 nums1[k] = nums2[j];
#                 j--;
#             }
#             k--;
#         }
#     }
# }

# JavaScript Solution
# var merge = function(nums1, m, nums2, n) {
#     let i = m - 1;
#     let j = n - 1;
#     let k = m + n - 1;

#     while (j >= 0) {
#         if (i >= 0 && nums1[i] > nums2[j]) {
#             nums1[k] = nums1[i];
#             i--;
#         } else {
#             nums1[k] = nums2[j];
#             j--;
#         }
#         k--;
#     }
# };