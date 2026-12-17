//package TT;
//
///*
//*
//    TikTok is growing, and the developers need more servers to keep up with all the new users. They have installed n servers across different locations, and each server is placed on a large grid. The jth server is located at the point (x[j], y[j]) on this grid.
//    The cost of connecting two servers, i and j, is the smaller of the two differences:
//    The difference between their x coordinates: |x[i] - x[j]|, or
//    The difference between their y coordinates: |y[i] - y[j]|
//    Here, |a| means the absolute value of the number a (ignoring any negative signs).
//
//    * Your task is to find the minimum cost to build a network where all the servers can communicate with each other, either directly or through other servers.
//
//    * Function Description
//    Complete the function minCostToConnectServers in the editor.
//    minCostToConnectServers has the following parameters:
//    1. int[] x: an array of integers representing the x coordinates of the servers
//    2. int[] y: an array of integers representing the y coordinates of the servers
//    Returns
//    int: the minimum cost to connect all servers
//*
//*Example 1:
//Input:  x = [2, 4, 8], y = [6, 10, 9]
//Output: 3
//*
//*Explanation:
//*
//To connect the servers, here's the strategy:
//Connect the first and second servers: The servers are at (2, 6) and (4, 10). The cost is calculated as min(|2 - 4|, |6 - 10|) = 2.
//Connect the second and third servers: The servers are at (4, 10) and (8, 9). The cost is min(|4 - 8|, |10 - 9|) = 1.
//Connect the first and third servers: The servers are at (2, 6) and (8, 9). The cost is min(|2 - 8|, |6 - 9|) = 3. However, we already have a cheaper way to connect them indirectly through the second server.
//
//So, the optimal way to connect the first and second servers for 2, and then the second and third servers for 1. Thus, the total minimum cost is 2 + 1 = 3.
//* */
//import java.util.*;
//
//class Edge {
//    int u, v, cost;
//
//    public Edge(int u, int v, int cost) {
//        this.u = u;
//        this.v = v;
//        this.cost = cost;
//    }
//}
//
//class UnionFind {
//    private int[] parent, rank;
//
//    public UnionFind(int n) {
//        parent = new int[n];
//        rank = new int[n];
//        for (int i = 0; i < n; i++) {
//            parent[i] = i;
//            rank[i] = 0;
//        }
//    }
//
//    public int find(int u) {
//        if (parent[u] != u) {
//            parent[u] = find(parent[u]);
//        }
//        return parent[u];
//    }
//
//    public boolean union(int u, int v) {
//        int rootU = find(u);
//        int rootV = find(v);
//        if (rootU == rootV) {
//            return false;
//        }
//        if (rank[rootU] > rank[rootV]) {
//            parent[rootV] = rootU;
//        } else if (rank[rootU] < rank[rootV]) {
//            parent[rootU] = rootV;
//        } else {
//            parent[rootV] = rootU;
//            rank[rootU]++;
//        }
//        return true;
//    }
//}
//
//public class ServerNetworkOptimization {
//    public int minCostToConnectServers(int[] x, int[] y) {
//        int n = x.length;
//        List<Edge> edges = new ArrayList<>();
//
//        // Create points list to store index, x, and y
//        List<int[]> points = new ArrayList<>();
//        for (int i = 0; i < n; i++) {
//            points.add(new int[]{i, x[i], y[i]});
//        }
//
//        // Add edges based on x-coordinate sorting
//        addEdgesBasedOnCoord(edges, points, true);
//
//        // Add edges based on y-coordinate sorting
//        addEdgesBasedOnCoord(edges, points, false);
//
//        // Sort edges by cost
//        edges.sort(Comparator.comparingInt(edge -> edge.cost));
//
//        // Kruskal's algorithm to find the MST
//        UnionFind uf = new UnionFind(n);
//        int minCost = 0;
//        for (Edge edge : edges) {
//            if (uf.union(edge.u, edge.v)) {
//                minCost += edge.cost;
//            }
//        }
//
//        return minCost;
//    }
//
//    private void addEdgesBasedOnCoord(List<Edge> edges, List<int[]> points, boolean sortByX) {
//        // Sort points by either x-coordinate or y-coordinate
//        if (sortByX) {
//            points.sort(Comparator.comparingInt(p -> p[1]));
//        } else {
//            points.sort(Comparator.comparingInt(p -> p[2]));
//        }
//
//        // Add edges between consecutive points
//        for (int i = 1; i < points.size(); i++) {
//            int u = points.get(i - 1)[0];
//            int v = points.get(i)[0];
//            int cost = Math.min(Math.abs(points.get(i - 1)[1] - points.get(i)[1]),
//                    Math.abs(points.get(i - 1)[2] - points.get(i)[2]));
//            edges.add(new Edge(u, v, cost));
//        }
//    }
//
//    public static void main(String[] args) {
//        ServerNetworkOptimization optimizer = new ServerNetworkOptimization();
//
//        // Test case 1
//        int[] x1 = {2, 4, 8};
//        int[] y1 = {6, 10, 9};
//        int result1 = optimizer.minCostToConnectServers(x1, y1);
//        System.out.println("Test case 1 result: " + result1); // Expected: 3
//
//        // Test case 2
//        int[] x2 = {1, 3, 6, 7};
//        int[] y2 = {2, 5, 8, 9};
//        int result2 = optimizer.minCostToConnectServers(x2, y2);
//        System.out.println("Test case 2 result: " + result2); // Expected: 6
//
//        // Test case 3
//        int[] x3 = {0, 0, 0, 0};
//        int[] y3 = {1, 2, 3, 4};
//        int result3 = optimizer.minCostToConnectServers(x3, y3);
//        System.out.println("Test case 3 result: " + result3); // Expected: 3
//
//        // Test case 4
//        int[] x4 = {1, 2, 3, 4};
//        int[] y4 = {0, 0, 0, 0};
//        int result4 = optimizer.minCostToConnectServers(x4, y4);
//        System.out.println("Test case 4 result: " + result4); // Expected: 3
//
//        // Test case 5
//        int[] x5 = {1, 2, 3};
//        int[] y5 = {1, 2, 3};
//        int result5 = optimizer.minCostToConnectServers(x5, y5);
//        System.out.println("Test case 5 result: " + result5); // Expected: 2
//    }
//}
//
//
//
//
