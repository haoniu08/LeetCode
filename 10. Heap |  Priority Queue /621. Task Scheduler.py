"""
621. Task Scheduler

You are given an array of CPU tasks, each labeled with a letter from A to Z, and a number n. 
Each CPU interval can be idle or allow the completion of one task. Tasks can be completed in any order, 
but there's a constraint: there has to be a gap of at least n intervals between two tasks with the same label.
Return the minimum number of CPU intervals required to complete all tasks.

Example 1:
Input: tasks = ["A","A","A","B","B","B"], n = 2
Output: 8
Explanation: A possible sequence is: A -> B -> idle -> A -> B -> idle -> A -> B.
After completing task A, you must wait two intervals before doing A again. The same applies to task B. In the 3rd interval, 
neither A nor B can be done, so you idle. By the 4th interval, you can do A again as 2 intervals have passed.

Example 2:
Input: tasks = ["A","C","A","B","D","B"], n = 1
Output: 6
Explanation: A possible sequence is: A -> B -> C -> D -> A -> B.
With a cooling interval of 1, you can repeat a task after just one other task.

Example 3:
Input: tasks = ["A","A","A", "B","B","B"], n = 3
Output: 10
Explanation: A possible sequence is: A -> B -> idle -> idle -> A -> B -> idle -> idle -> A -> B.
There are only two types of tasks, A and B, which need to be separated by 3 intervals. This leads to idling twice between repetitions of these tasks.

Constraints:
1 <= tasks.length <= 104
tasks[i] is an uppercase English letter.
0 <= n <= 100
"""
from collections import Counter, deque
import heapq
from heapq import heapify, heappush, heappop

def task_scheduler(tasks: list[list[int]]) -> int:
    task_cnt = Counter(tasks)
    max_heap = [-cnt for cnt in task_cnt.values()]
    heapify(max_heap)

    q = deque()
    time = 0
    while max_heap or q:
        time += 1
        # release tasks whose cooldown has expired
        if q and q[0][1] == time:
            cnt, time = q.popleft()
            heappush(max_heap, cnt)
        # exucute the most frequent task
        if max_heap:
            cnt = heappop(max_heap) + 1
            # if the task still has remaining ocurrences
            if cnt:
                q.append((cnt, time + n + 1))
    return time

def least_interval_math(tasks: list[list[int]]) -> int:
    """
    min_time = (max_freq - 1) * (n + 1) + cnt_of_max_freq
    """
    tasks_cnt = Counter(tasks)
    max_freq = max(cnt for cnt in tasks_cnt.values())
    max_freq_cnt = sum(
        1 for cnt in tasks_cnt.values()
        if cnt == max_freq
    )
    min_time = (max_freq - 1) * (n + 1) + max_freq_cnt

    return max(len(tasks), min_time)