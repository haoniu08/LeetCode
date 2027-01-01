"""
DEC-30-2026
1791. Find Center of Star Graph

There is an undirected star graph consisting of n nodes labeled from 1 to n. 
A star graph is a graph where there is one center node and exactly n - 1 edges that connect the center node with every other node.
You are given a 2D integer array edges where each edges[i] = [ui, vi] indicates that there is an edge between the nodes ui and vi. 
Return the center of the given star graph.

Example 1:
Input: edges = [[1,2],[2,3],[4,2]]
Output: 2
Explanation: As shown in the figure above, node 2 is connected to every other node, so 2 is the center.

Example 2:
Input: edges = [[1,2],[5,1],[1,3],[1,4]]
Output: 1

Constraints:
3 <= n <= 105
edges.length == n - 1
edges[i].length == 2
1 <= ui, vi <= n
ui != vi
The given edges represent a valid star graph.
"""
from collections import Counter

node_edges = Counter()      # not = Counter
print(node_edges)


def find_center(self, edges: list[list[int]]) -> int:
    node_edges = Counter()
    center = max_edges = 0
    for u, v in edges:
        node_edges[u] += 1
        if node_edges[u] == len(edges):
            return u
        node_edges[v] += 1
        if node_edges[v] == len(edges):
            return v

def find_center_optimal(self, edges: list[list[int]]) -> int:
    first_edge = edges[0]
    second_edge = edges[1]

    return first_edge[0] if first_edge[0] in second_edge else first_edge[1]
