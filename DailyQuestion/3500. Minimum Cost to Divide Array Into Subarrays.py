"""
DEC-17-2026
3500. Minimum Cost to Divide Array Into Subarrays

You are given two integer arrays, nums and cost, of the same size, and an integer k.
You can divide nums into subarrays. The cost of the ith subarray consisting of elements nums[l..r] is:
(nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r]).
Note that i represents the order of the subarray: 1 for the first subarray, 2 for the second, and so on.
Return the minimum total cost possible from any valid division.

Example 1:
Input: nums = [3,1,4], cost = [4,6,6], k = 1
Output: 110
Explanation:
The minimum total cost possible can be achieved by dividing nums into subarrays [3, 1] and [4].
The cost of the first subarray [3,1] is (3 + 1 + 1 * 1) * (4 + 6) = 50.
The cost of the second subarray [4] is (3 + 1 + 4 + 1 * 2) * 6 = 60.

Example 2:
Input: nums = [4,8,5,1,14,2,2,12,1], cost = [7,2,8,4,2,2,1,1,2], k = 7
Output: 985
Explanation:
The minimum total cost possible can be achieved by dividing nums into subarrays [4, 8, 5, 1], [14, 2, 2], and [12, 1].
The cost of the first subarray [4, 8, 5, 1] is (4 + 8 + 5 + 1 + 7 * 1) * (7 + 2 + 8 + 4) = 525.
The cost of the second subarray [14, 2, 2] is (4 + 8 + 5 + 1 + 14 + 2 + 2 + 7 * 2) * (2 + 2 + 1) = 250.
The cost of the third subarray [12, 1] is (4 + 8 + 5 + 1 + 14 + 2 + 2 + 12 + 1 + 7 * 3) * (1 + 2) = 210.

Constraints:
1 <= nums.length <= 1000
cost.length == nums.length
1 <= nums[i], cost[i] <= 1000
1 <= k <= 1000
"""


"""
thoughts :

1st part of the cost is a prefix_sum + idx * k
2nd part of the cost is sum(nums[start: end + 1])

sum = 1st p * 2nd P     -   to minimize this
if both negative or both positive, we need both min
if one of them is negative and another is positive, we need 1 to be min and another to be max
"""

def divide_array_with_min_cost_1st_try_BF(nums: list[int]) -> int:

    """Rubbish"""
    min_cost = math.inf
    n = len(nums)
    prefix_sum = 0

    for i in range(n):
        prefix_sum += nums[i]
        outter_cost = prefix_sum * k * i
        inner_cost = 0
        for j in range(i + 1, n):
            # prefix_sum += nums[j]
            # inner_cost += nums[j]
            inner_cost += cost[j]
        cost = outter_cost * inner_cost
        min_cost = min(min_cost, cost)
    
    return min_cost


import math
def divide_array_with_min_cost_fix_BF_GPT(nums: list[int], cost: list[int], k: int) -> int:
    """
    Recursive/Backtracking + prefix_sum

    TIME    O(2^N)
    SPACE   O(N)
    """
    n = len(nums)
    prefix_sum = [0] * (n + 1)
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + nums[i]
    
    def dfs(left: int, order: int) -> int:
        if left == n:
            return 0
        
        min_cost = math.inf
        inner_cost = 0 

        for right in range(left, n):
            outer_cost = prefix_sum[right + 1] + k * order
            inner_cost += cost[right]
            cur_cost = outer_cost * inner_cost
            rem_cost = dfs(right + 1, order + 1)
            min_cost = min(min_cost, cur_cost + rem_cost)

        return min_cost
    
    return dfs(0, 1)




nums1 = [3,1,4] 
cost1 = [4,6,6]
k1 = 1
output1 = 110

nums2 = [4,8,5,1,14,2,2,12,1]
cost2 = [7,2,8,4,2,2,1,1,2] 
k2 = 7
output2 = 985

assert divide_array_with_min_cost_fix_BF_GPT(nums1, cost1, k1) == output1
assert divide_array_with_min_cost_fix_BF_GPT(nums2, cost2, k2) == output2



def divide_array_with_min_cost_offcial_ans(nums: list[int], cost: list[int], k: int) -> int:
    n = len(nums)
    s = [0] * (n + 1)
    c = [0] * (n + 1)
    for i in range(n):
        s[i + 1] = s[i] + nums[i]
        c[i + 1] = c[i] + cost[i]
    
    f = [0] * (n + 1)
    q = [0] * (n + 1)
    head = 0
    tail = 1

    for i in range(1, n + 1):
        slope = s[i] + k
        while tail - head >= 2:
            a, b = q[head], q[head + 1]
            if f[b] - f[a] <= slope * (c[b] - c[a]):
                head += 1
            else:
                break
        j = q[head]
        f[i] = f[j] + s[i] * (c[i] - c[j]) + k * (c[n] - c[j])
        
        while tail - head >= 2:
            a, b, = q[tail - 2], q[tail - 1]
            if (f[b] - f[a]) * (c[i] - c[b]) >= (f[i] - f[b]) * (c[b] - c[a]):
                tail -= 1
            else:
                break
        q[tail] = i
        tail += 1
    
    return f[n]



assert divide_array_with_min_cost_offcial_ans(nums1, cost1, k1) == output1
assert divide_array_with_min_cost_offcial_ans(nums2, cost2, k2) == output2


nums3 = [37,27,3]
cost3 = [27,10,6]
k3 = 50
output3 = 5021

assert divide_array_with_min_cost_offcial_ans(nums3, cost3, k3) == output3
