"""
215. Kth Largest Element in an Array

Given an integer array nums and an integer k, return the kth largest element in the array.
Note that it is the kth largest element in the sorted order, not the kth distinct element.
Can you solve it without sorting?

Example 1:
Input: nums = [3,2,1,5,6,4], k = 2
Output: 5

Example 2:
Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4

Constraints:
1 <= k <= nums.length <= 105
-104 <= nums[i] <= 104
"""

def kth_largest_element(nums: list[int], k: int) -> int:
    target_idx = len(nums) - k

    def quick_select(l, r):
        pivot, cur = nums[r], l
        for idx in range(l, r):
            if nums[idx] <= pivot:
                nums[idx], nums[cur] = nums[cur], nums[idx]
                cur += 1
        # could have reached the answer
        nums[cur], nums[idx] = nums[idx], nums[cur]
        if cur > target_idx:
            return quick_select(l, cur - 1)
        elif cur < target_idx:
            return quick_select(cur + 1, r)
        else:
            return nums[cur]
    
    return quick_select(0, len(nums) - 1)



def kth_largest_element_opt1(nums: list[int], k: int) -> int:
    def quick_select(nums, k):
        pivot = random.choice(nums)
        left, mid, right = [], [], []

        for num in nums:
            if num > pivot:
                left.append(num)
            elif num < pivot:
                right.append(num)
            else:
                mid.append(num)
        
        if k <= len(left):
            return quick_select(left, k)
        
        if len(left) + len(mid) < k:
            return quick_select(right, k - len(left) - len(mid))
        
        return pivot
    
    return quick_select(nums, k)

# def kth_largest_element_optimized(nums: list[int], k: int) -> int:
    
