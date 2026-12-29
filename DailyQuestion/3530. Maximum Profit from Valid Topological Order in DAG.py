"""
DEC-28-2026
3530. Maximum Profit from Valid Topological Order in DAG

You are given a Directed Acyclic Graph (DAG) with n nodes labeled from 0 to n - 1, represented by a 2D array edges, 
where edges[i] = [ui, vi] indicates a directed edge from node ui to vi. Each node has an associated score given in an array score, 
where score[i] represents the score of node i.

You must process the nodes in a valid topological order. Each node is assigned a 1-based position in the processing order.
The profit is calculated by summing up the product of each node's score and its position in the ordering.
Return the maximum possible profit achievable with an optimal topological order.
A topological order of a DAG is a linear ordering of its nodes such that for every directed edge u → v, node u comes before v in the ordering.


Example 1:
Input: n = 2, edges = [[0,1]], score = [2,3]
Output: 8
Explanation:
Node 1 depends on node 0, so a valid order is [0, 1].
Node	Processing Order	Score	Multiplier	Profit Calculation
0	1st	2	1	2 × 1 = 2
1	2nd	3	2	3 × 2 = 6
The maximum total profit achievable over all valid topological orders is 2 + 6 = 8.

Example 2:
Input: n = 3, edges = [[0,1],[0,2]], score = [1,6,3]
Output: 25
Explanation:
Nodes 1 and 2 depend on node 0, so the most optimal valid order is [0, 2, 1].
Node	Processing Order	Score	Multiplier	Profit Calculation
0	1st	1	1	1 × 1 = 1
2	2nd	3	2	3 × 2 = 6
1	3rd	6	3	6 × 3 = 18
The maximum total profit achievable over all valid topological orders is 1 + 6 + 18 = 25.

Constraints:
1 <= n == score.length <= 22
1 <= score[i] <= 105
0 <= edges.length <= n * (n - 1) / 2
edges[i] == [ui, vi] denotes a directed edge from ui to vi.
0 <= ui, vi < n
ui != vi
The input graph is guaranteed to be a DAG.
There are no duplicate edges.
"""

def maxProfit_first_attempt(self, n: int, edges: List[List[int]], score: List[int]) -> int:
    graph = [[] for _ in range(n)]
    indegrees = [0] * n
    for u, v in edges:
        graph[u].append([score[v], v])
        indegrees[v] += 1
    
    for node in graph:
        if node:
            node.sort()
    # starts = [[score[node], node] for node in indegrees if indegrees[node] == 0]
    starts = [[score[node], node] for node in range(n) if indegrees[node] == 0]
    starts.sort()
    queue = deque()
    for score, node in starts:
        queue.append(node)

    res = []
    cost = 0
    while queue:
        cur_node = queue.popleft()
        res.append(cur_node)
        # cost += len(res) * cur_node
        cost += len(res) * score[cur_node]

        if len(res) == n:
            return cost
        for score, neighbor in graph[cur_node]:
            indegrees[neighbor] -= 1
            if indegrees[neighbor] == 0:
                queue.append(neighbor)




class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            score.sort()
            return sum(s * i for i, s in enumerate(score, 1))

        # 记录每个节点的先修课（直接前驱）
        pre = [0] * n
        for x, y in edges:
            pre[y] |= 1 << x

        f = [-1] * (1 << n)
        f[0] = 0
        for s, fs in enumerate(f):
            if fs < 0:  # 不合法状态，比如已经学完后面的课程，但前面的课程还没学
                continue
            i = s.bit_count() + 1  # 已学课程数加一
            # 枚举还没学过的课程 j，且 j 的所有先修课都学完了
            for j, p in enumerate(pre):
                if (s >> j & 1) == 0 and (s | p) == s:
                    new_s = s | 1 << j
                    r = f[s] + score[j] * i
                    if r > f[new_s]:  # 手写 max
                        f[new_s] = r
        return f[-1]

"""作者：灵茶山艾府
链接：https://leetcode.cn/problems/maximum-profit-from-valid-topological-order-in-dag/solutions/3663054/pai-lie-xing-zhuang-ya-dpcong-ji-yi-hua-z67rp/
来源：力扣（LeetCode）
著作权归作者所有。商业转载请联系作者获得授权，非商业转载请注明出处。"""