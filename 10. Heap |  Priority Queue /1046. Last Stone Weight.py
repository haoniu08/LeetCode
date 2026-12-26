"""
1046. Last Stone Weight.py

You are given an array of integers stones where stones[i] is the weight of the ith stone.
We are playing a game with the stones. On each turn, we choose the heaviest two stones and smash them together. 
Suppose the heaviest two stones have weights x and y with x <= y. The result of this smash is:
If x == y, both stones are destroyed, and
If x != y, the stone of weight x is destroyed, and the stone of weight y has new weight y - x.
At the end of the game, there is at most one stone left.
Return the weight of the last remaining stone. If there are no stones left, return 0.

Example 1:
Input: stones = [2,7,4,1,8,1]
Output: 1
Explanation: 
We combine 7 and 8 to get 1 so the array converts to [2,4,1,1,1] then,
we combine 2 and 4 to get 2 so the array converts to [2,1,1,1] then,
we combine 2 and 1 to get 1 so the array converts to [1,1,1] then,
we combine 1 and 1 to get 0 so the array converts to [1] then that's the value of the last stone.

Example 2:
Input: stones = [1]
Output: 1

Constraints:
1 <= stones.length <= 30
1 <= stones[i] <= 1000
"""

import heapq
from heapq import heapify, heappop, heappush, heapreplace

def last_stone_weight(stones: list[int]) -> int:
    """
    heapify the array but reversed, 
    pop negative and push negative
    """
    if len(stones) == 1:
        return stones[0]
        
    max_heap = [-stone for stone in stones]
    heapify(max_heap)

    while len(max_heap) > 1:
        largest = -heappop(max_heap)
        second_largest = -heappop(max_heap)
        if abs(largest - second_largest) > 0:
            heappush(max_heap, -abs(largest - second_largest))
    
    return -max_heap[0] if len(max_heap) > 0 else 0





nums = [2, 1, 3, 4]
print(nums)
nums1 = heapify(nums)
print(nums1)    # expects None, heapify - in place
# nums1 = heapify(nums, reverse=True)   # cannot
print(nums)     # [1, 2, 3, 4]