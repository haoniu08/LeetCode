"""
4121. Minimum Cost to Make All Array Elements Equal

You are given an integer array nums of length n.
You may perform any of the following operations any number of times, in any order.

Prefix operation: Choose an index i such that 0 < i < n - 1, and set all elements from index 0 to i - 1 to nums[i]. 
The cost of this operation is i * nums[i].
Suffix operation: Choose an index i such that 0 < i < n - 1, and set all elements from index i + 1 to n - 1 to nums[i]. 
The cost of this operation is (n - i - 1) * nums[i].
The cost is based on the current value of nums[i] and includes every element in the chosen prefix or suffix, 
even if it already equals nums[i].

Return the minimum total cost required to make all elements of nums equal.

Example 1:
Input: nums = [1,2,3]
Output: 4
Explanation:
One sequence of operations that achieves the minimum cost is as follows:
nums	Operation	i	Modified nums	Cost
[1, 2, 3]	Suffix	1	[1, 2, 2]	(3 - 1 - 1) * 2 = 2
[1, 2, 2]	Prefix	1	[2, 2, 2]	1 * 2 = 2
Hence, the total cost is 2 + 2 = 4.

Example 2:
Input: nums = [3,3,3,6,3,3]
Output: 9
Explanation:
One sequence of operations that achieves the minimum cost is as follows:
nums	Operation	i	Modified nums	Cost
[3, 3, 3, 6, 3, 3]	Suffix	2	[3, 3, 3, 3, 3, 3]	(6 - 2 - 1) * 3 = 9
Hence, the total cost is 9.

Example 3:
Input: nums = [3,4,4,5,4,4,3]
Output: 20
Explanation:
One sequence of operations that achieves the minimum cost is as follows:
nums	Operation	i	Modified nums	Cost
[3, 4, 4, 5, 4, 4, 3]	Prefix	4	[4, 4, 4, 4, 4, 4, 3]	4 * 4 = 16
[4, 4, 4, 4, 4, 4, 3]	Suffix	5	[4, 4, 4, 4, 4, 4, 4]	(7 - 5 - 1) * 4 = 4
Hence, the total cost is 16 + 4 = 20.

Constraints:
3 <= n == nums.length <= 105
1 <= nums[i] <= 109
"""


def minCost(self, nums: list[int]) -> int:
    """
    BF 1st try
    prefx and suffix for every position (1, len(nums) - 1)

    O(N^2)
    O(1)
    
    prefix = left * num
    suffix = (n - right - 1) * num
    cost for the interval: (n - group_len) * num
    """

    res = inf
    for idx in range(1, len(nums) - 1):
        left = right = idx
        while left > 0 and nums[left] == nums[left - 1]:
            left -= 1
        while right < len(nums) - 1 and nums[right] == nums[right + 1]:
            right += 1
        group_len = right - left + 1
        cur_cost = (len(nums) - group_len) * nums[idx]
        # if nums[idx] == nums[idx - 1]:
            # continue
        # cur_cost = idx * nums[idx] + (len(nums) - idx - 1) * nums[idx]
        res = min(res, cur_cost)
    
    return res

import math
def min_cost(nums: list[int]) -> int:
    res = inf
    n = len(nums)
    # right = 0
    left = 0

    # while right < n:
    while left < n:
        right = left
        # while right < n - 1 and nums[right] == nums[right + 1]:
        while right < n - 1 and nums[left] == nums[right + 1]:
            right += 1
        
        if left < n - 1 and right > 0:
            group_len = (right - left + 1)
            cur_cost = (n - group_len) * nums[left]
            res = min(cur_cost, res)
        
        left = right + 1
    
    return res 

