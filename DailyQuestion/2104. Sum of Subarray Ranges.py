"""
DEC-19-2026
2104. Sum of Subarray Ranges

You are given an integer array nums. The range of a subarray of nums is the difference between 
the largest and smallest element in the subarray.
Return the sum of all subarray ranges of nums.
A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
Input: nums = [1,2,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0 
[2], range = 2 - 2 = 0
[3], range = 3 - 3 = 0
[1,2], range = 2 - 1 = 1
[2,3], range = 3 - 2 = 1
[1,2,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.

Example 2:
Input: nums = [1,3,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0
[3], range = 3 - 3 = 0
[3], range = 3 - 3 = 0
[1,3], range = 3 - 1 = 2
[3,3], range = 3 - 3 = 0
[1,3,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 2 + 0 + 2 = 4.

Example 3:
Input: nums = [4,-2,-3,4,1]
Output: 59
Explanation: The sum of all subarray ranges of nums is 59.
 
Constraints:
1 <= nums.length <= 1000
-109 <= nums[i] <= 109
 
Follow-up: Could you find a solution with O(n) time complexity?
"""

"""
will 2 pointers work? 
"""

def subarray_ranges(nums: list[int]) -> int:
    """
    Brute Force
    TIME    O(N^2)
    SPACe   O(1)
    """
    n = len(nums)
    res = 0
    for i in range(n):
        cur_min = nums[i]
        cur_max = nums[i]
        cur_sum = 0
        for j in range(i + 1, n):
            cur_min = min(cur_min, nums[j])
            cur_max = max(cur_max, nums[j])
            cur_sum += (cur_max - cur_min)
        res += cur_sum
    return res

def subarray_ranges_n_1st_try(nums: list[int]) -> int:
    """
    2 pointers start from the middle and expand, but move 1 pointer a time
    """
    n = len(nums)
    res = 0

    # left = right = n // 2
    # if n % 2 == 0:
    #     right += 1
    # cur_max = max(-math.inf, nums[left], nums[right]) 
    # cur_min = min(math.inf, nums[left], nums[right]) 
    steps = 0
    while left > -1 and right < n:
        cur_max = max(cur_max, nums[left], nums[right]) 
        cur_min = min(cur_min, nums[left], nums[right]) 
        res += (cur_max - cur_min)
        if steps % 2 == 0:
            right += 1
        else:
            left -= 1
        steps += 1
    
    return res


def subarray_ranges_ans(nums: list[int]) -> int:
    n = len(nums)

    def get_contribution(is_max: bool) -> int:
        stack = []
        total = 0
        for right in range(n + 1):
            while stack and (
                right == n
                or (is_max and nums[stack[-1]] < nums[right])
                or (not is_max and nums[stack[-1]] > nums[right])
            ):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                left_count = mid - left
                right_count = right - mid
                total += nums[mid] * left_count * right_count
            if right < n:
                stack.append(right)
        return total
    max_sum = get_contribution(is_max=True)
    min_sum = get_contribution(is_max=False)

    return max_sum - min_sum
