"""
Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

Example 1:

Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]

Example 2:

Input: nums = [1], k = 1
Output: [1]

"""
from typing import List
import heapq

class Solution:
    def topFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        pre = []

        for num in nums:
            if num not in map:
                map[num] = 1
            else:
                map[num] += 1

        for value in map.values():
            pre.append(value)            

        pre.sort()
        pre = pre[-k:] 

        result = []

        for (key, value) in map.items():
            if value in pre:
                result.append(key)

        return(result)   
    
    def topFrequent2(self, nums: List[int], k: int) -> List[int]:
        count = {}    
        freq = [[] for i in range(len(nums) + 1)]
        
        for num in nums:
            count[num] = 1 + count.get(num, 0) 
        for num, cnt in count.items():
            freq[cnt].append(num)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res


    def topKFrequentHeap(self, nums: List[int]) -> List[int]:
        count = {}    
        for num in nums:
            count[num] = 1 + count.get(num, 0) 
        
        heap = []
        for num in count.keys():
            heapq.heappush(heap, (count[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res







solution = Solution()

sample_input = [1,1,1,2,2,100]
k = 2
print(solution.topFrequent2(sample_input, 2))