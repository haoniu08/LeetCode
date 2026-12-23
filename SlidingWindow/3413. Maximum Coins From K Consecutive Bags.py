"""
3413. Maximum Coins From K Consecutive Bags

There are an infinite amount of bags on a number line, one bag for each coordinate. Some of these bags contain coins.
You are given a 2D array coins, where coins[i] = [li, ri, ci] denotes that every bag from li to ri contains ci coins.
The segments that coins contain are non-overlapping.
You are also given an integer k.
Return the maximum amount of coins you can obtain by collecting k consecutive bags.

Example 1:
Input: coins = [[8,10,1],[1,3,2],[5,6,4]], k = 4
Output: 10
Explanation:
Selecting bags at positions [3, 4, 5, 6] gives the maximum number of coins: 2 + 0 + 4 + 4 = 10.

Example 2:
Input: coins = [[1,10,3]], k = 2
Output: 6
Explanation:
Selecting bags at positions [1, 2] gives the maximum number of coins: 3 + 3 = 6.

Constraints:
1 <= coins.length <= 105
1 <= k <= 109
coins[i] == [li, ri, ci]
1 <= li <= ri <= 109
1 <= ci <= 1000
The given segments are non-overlapping.
"""

def maximumCoins_SlidingWindow(self, coins: List[List[int]], k: int) -> int:
    """
    create intervals? 
    sort based num coins then interval length? 

    TIME    O(n + m)	
    SPACE   O(m)
    """

    # coins_sorted = sorted(coins key=lambda x: (x[2], x[1] - x[0]), reverse=True)

    max_places = max(right for left, right, coin in coins)
    # coins_sorted = sorted(coins key=lambda x:x[0])

    coin_array = [0] * (max_places + 1)

    for left, right, coin in coins:
        for i in range(left, right + 1):
            coin_array[i] = coin

    if k >= len(coin_array):
        return sum(coin_array)
    
    cur_sum = sum(coin_array[:k])
    res = cur_sum

    for right in range(k, len(coin_array)):
        cur_sum += coin_array[right]
        cur_sum -= coin_array[right - k]

        res = max(res, cur_sum)
    
    # res = -inf
    # # for i in range(len(coin_array)):
    # for i in range(len(coin_array) - k + 1):
    #     cur_max = 0
    #     # for j in range(k):
    #     for j in range(i, i + k):
    #         cur_max += coin_array[j]
    #     res = max(cur_max, res)

    return res


def maximum_coins(coins: list[list[int]]) -> int:
    coins.sort(key=lambda x:x[0])
    n = len(coins)
    res = 0

    right = 0
    cur_sum = 0

    for left in range(n):
        window_end = coins[left][0] + k - 1
        while right < n and coins[right][0] <= window_end:
            l, r, c = coins[right]
            cur_sum += (r - l + 1) * c
            right += 1
        l, r, c = coins[right - 1]
        excess = max(0, r - window_end) * c
        res = max(res, cur_sum - excess)

        l, r, c = coins[left]
        cur_sum -= (r - l + 1) * c

    left = n - 1
    cur_sum = 0

    # case 2: align with interval's end
    left = n - 1
    cur_sum = 0
    for right in range(n - 1, -1, -1):
        window_start = coins[right][1] - k + 1
        while left >= 0 and coins[left][1] >= window_start:
            l, r, c = coins[left]
            cur_sum += (r - l + 1) * c
            left -= 1
        l, r, c = coins[left + 1]
        excess = max(0, window_start - l) * c

        res = max(res, cur_sum - excess)
        l, r, c = coins[right]
        cur_sum -= (r - l + 1) * c
    
    return res    