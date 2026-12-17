"""
The median is the middle value in an ordered integer list. If the size of the list is even,
there is no middle value, and the median is the mean of the two middle values.

For example, for arr = [2,3,4], the median is 3.
For example, for arr = [2,3], the median is (2 + 3) / 2 = 2.5.

Implement the MedianFinder class:
MedianFinder() initializes the MedianFinder object.
void addNum(int num) adds the integer num from the data stream to the data structure.
double findMedian() returns the median of all elements so far. Answers within 10-5 of the actual answer will be accepted.
 
Example 1:
Input
["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
[[], [1], [2], [], [3], []]
Output
[null, null, null, 1.5, null, 2.0]

Explanation
MedianFinder medianFinder = new MedianFinder();
medianFinder.addNum(1);    // arr = [1]
medianFinder.addNum(2);    // arr = [1, 2]
medianFinder.findMedian(); // return 1.5 (i.e., (1 + 2) / 2)
medianFinder.addNum(3);    // arr[1, 2, 3]
medianFinder.findMedian(); // return 2.0
"""
# Use Heap
import heapq

class MedianFinder:

    def __init__(self):
        """
        small - maxH
        large - minH
        """
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:

        # check which heap to push the value
        if (self.large and num > self.large[0]):
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -1 * num)

        # size uneven
        if len(self.small) > len(self.large) + 1:
            val = heapq.heappop(self.small) * -1
            heapq.heappush(self.large, val)
        if len(self.small) < len(self.large) - 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)

    def findMedian(self) -> float:
        if len(self.small) == len(self.large):
            return (-1 * self.small[0] + self.large[0]) / 2
        elif len(self.small) > len(self.large):
            return self.small[0] * -1
        else:
            return self.large[0]


# Exceeds Time Limit
class MedianFinderExceedsTimeLimit:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:
        """
        can be done use:
        bisect.insort(self.arr, num)
        """
        if len(self.arr) == 0:
            self.arr.append(num)
        else:
            # binary search to find the right place?
            l, r = 0, len(self.arr)
            # while r >= l:
            while r > l:
                mid = (l + r) // 2
                if self.arr[mid] > num:
                    r = mid
                else:
                    # l = mid
                    l = mid + 1
            
            """
            all here can be done via:
            self.arr.insert(l, num)
            """

            self.arr.append(0) # append a dummy node to increase array size
            # for i in range(len(self.arr), r, -1):
            for i in range(len(self.arr) - 1, l, -1):
                # self.arr[i + 1] = self.arr[i]
                self.arr[i] = self.arr[i - 1]
            self.arr[l] = num
                
    def findMedian(self) -> float:
        mid = len(self.arr) // 2
        # if len(self.arr) // 2 != 0:
        if len(self.arr) % 2 != 0:
            return self.arr[mid]
        else:
            return (self.arr[mid] + self.arr[mid - 1]) / 2


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()