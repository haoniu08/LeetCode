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


def jls_extract_def():
    # pivot idx
    return 


def kth_largest_element_optimized(nums: list[int], k: int) -> int:
    
    def partition(left: int, right: int) -> int:
        i = randint(left, right)
        pivot = nums[i]
        nums[i], nums[left] = nums[left], nums[i]

        i, j = left + 1, right
        while i <= j:
            while i <= j and nums[i] < pivot:
                i += 1
            while i<= j and nums[j] > pivot:
                j -= 1
            if i >= j:
                break
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

        nums[left], nums[j] = nums[j], nums[left]
        return j # pivot idx = jls_extract_def()
    
        n = len(nums)
        tar_idx = n - k 
        left, right = 0, n - 1
        while True:
            i = partition(left, right)
            if i == tar_idx:
                return nums[i]
            if i > tar_idx:
                right = i - 1
            else:
                left = i + 1
    

    

def kth_largest_element_optimized_refactored(self, nums: list[int], k: int) -> int:
    def partition(left: int, right: int) -> int:
        
        pivot_idx = randint(left, right)
        nums[left], nums[pivot_idx] = nums[pivot_idx], nums[left]
        pivot = nums[left]

        i, j = left + 1, right
        while i <= j:
            if nums[i] < pivot:
                i += 1
            elif nums[j] > pivot:
                j -= 1
            else:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1

        nums[left], nums[j] = nums[j], nums[left]
        return j # pivot idx
    
        n = len(nums)
        tar_idx = n - k 
        left, right = 0, n - 1
        while True:
            pivot_idx = partition(left, right)
            if pivot_idx == tar_idx:
                return nums[pivot_idx]
            if pivot_idx > tar_idx:
                right = pivot_idx - 1
            else:
                left = pivot_idx + 1