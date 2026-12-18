"""
DEC-16-2026

You are given an integer array nums.
A subarray is arithmetic if the difference between consecutive elements in the subarray is constant.
You can replace at most one element in nums with any integer. Then, you select an arithmetic subarray from nums.
Return an integer denoting the maximum length of the arithmetic subarray you can select.

Example 1:
Input: nums = [9,7,5,10,1]
Output: 5
Explanation:
Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.

Example 2:
Input: nums = [1,2,6,7]
Output: 3
Explanation:
Replace nums[0] = 1 with -2. The array becomes [-2, 2, 6, 7].
Select the subarray [-2, 2, 6, 7], which is arithmetic because consecutive elements have a common difference of 4.

Constraints:
4 <= nums.length <= 105
1 <= nums[i] <= 105

Similar ones:
3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
3830. Longest Alternating Subarray After Removing At Most One Element
"""

"""
case 1: change 1st
case 2: change 2nd
case 3: change 3rd or later
"""

# BF_1
def longest_arithmetic(nums: list[int]) -> int:
    """
    TIME    O(N^2)
    SPACE   O(1)
    """
    n = len(nums)
    max_len = 3

    for i in range(n - 2):
        a, b, c = nums[i], nums[i + 1], nums[i + 2]
        # (expected starting value, common diff)
        candidates = [
            (b - (c - b), c - b),   # change 1st
            (a, b - a)              # change 3rd or later
        ]
        # change 2nd
        if (c - a) % 2 == 0:
            candidates.append((a, (c - a) // 2))

        for start, cur_diff in candidates:
            miss = 0
            for j in range(i, n):
                expected = start + (j - i) * cur_diff
                if nums[j] != expected:
                    miss += 1
                if miss > 1:
                    break
                max_len = max(max_len, j - i + 1)
            # early exit
            if max_len == n:
                return n
    return max_len



nums1 = [9,7,5,10,1]
assert longest_arithmetic(nums1) == 5

nums2 = [1,2,6,7]
assert longest_arithmetic(nums2) == 3

print('All tests passed! (BF implementation)')




def longest_arithmetic_optimal(nums: list[int]) -> int:
    """
    group & traverse (less error prune)
    Outter loop:
        before traversal - record starting pointer
        after traversal - update max_len
    Inner loop:
        traverse the nums array, find the current max_len

    TIME    O(N)
    SPACE   O(1)
    """
    n = len(nums)
    ans = 0
    i = 1

    while True:
        start = i - 1
        diff = nums[i] - nums[i - 1]
        i += 1
        while i < n and nums[i] - nums[i - 1] == diff:
            i += 1
        # [start, i - 1] is arithmetic subarray, so 2 options from here, change nums[start - 1] or nums[i]

        # change nums[start - 1]
        if start >= 2 and nums[start] - nums[start - 2] == diff * 2:
            ans = max(ans, i - start + 2)
        else:   # left furthest point is max(0, or start - 1)
            # ans = max(ans, i - max(0, start - 1))
            cur_len = i - start
            if start > 0:
                cur_len += 1
            ans = max(cur_len, ans)

        if i == n:
            return ans

        # change nums[i]
        if i < n - 1 and nums[i + 1] - nums[i - 1] == diff * 2:
            j = i + 2
            while j < n and nums[j] - nums[j - 1] == diff:
                j += 1
            ans = max(ans, j - start)
        else:
            ans = max(ans, i - start + 1)



nums1 = [9,7,5,10,1]
assert longest_arithmetic_optimal(nums1) == 5

nums2 = [1,2,6,7]
assert longest_arithmetic_optimal(nums2) == 3
print('All tests passed! (optimal implementation)')



test_cases = [
    ([9, 7, 5, 10, 1], 5),
    ([1, 2, 6, 7], 3),

    # Already arithmetic
    ([1, 2, 3, 4], 4),
    ([5, 5, 5, 5, 5], 5),
    ([9, 7, 5, 3, 1], 5),

    # Replacement positions
    ([100, 3, 5, 7, 9], 5),
    ([1, 3, 5, 7, 100], 5),
    ([1, 3, 100, 7, 9], 5),

    # Merge and extend
    ([1, 3, 5, 100, 9, 11, 13], 7),
    ([1, 3, 5, 100, 11, 13, 15], 4),
    ([1, 2, 3, 5, 7, 9], 5),

    # Special differences
    ([5, 5, 100, 5, 5], 5),
    ([1, 2, 4, 7], 3),
    ([1, 2, 1, 2, 1, 2], 3),

    # Multiple mismatches
    ([1, 3, 100, 200, 9, 11], 3),

    # Maximum input size
    (list(range(1, 100001)), 100000),
    ([1] * 100000, 100000),
]


for nums, expected in test_cases:
    actual = longest_arithmetic_optimal(nums)
    assert actual == expected, (
        f"Expected: {expected}, Actual: {actual}"
    )
