import heapq

class Solution:
    def putMarblesGreedy(self, weights: list[int], k: int) -> int:
        """
        Greedy + sorting
        time    O(n log n)
        space   O(n)
        """
        if k == 1:
            return 0
        
        splits = []
        for i in range(len(weights) - 1):
            splits.append(weights[i] + weights[i + 1])
        splits.sort()

        i = k - 1
        maxS = weights[0] + weights[-1] + sum(splits[-i:])
        minS = weights[0] + weights[-1] + sum(splits[:i])

        return maxS - minS
    
    def putMarblesHeap(self, weights: list[int], k: int) -> int:
        """
        Heap-
        time    O(n log k)
        space   O(n)    ❌  O(k)
        """
        if k == 1:
            return 0
        maxHeap = []
        minHeap = []

        for i in range(len(weights) - 1):
            split = weights[i] + weights[i + 1]
            if len(maxHeap) < k - 1:
                heapq.heappush(maxHeap, split)
            else:
                heapq.heappushpop(maxHeap,split)

            if len(minHeap) < k - 1:
                heapq.heappush(minHeap, -split)
            else:
                heapq.heappushpop(minHeap, -split)
            
        maxS = sum(maxHeap)
        minS = -sum(minHeap)
        
        return maxS - minS



