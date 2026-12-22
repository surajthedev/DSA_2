# You are given an integer n denoting the number of nodes of a weighted directed graph. The nodes are numbered from 0 to n - 1.

# You are also given a 2D integer array edges where edges[i] = [fromi, toi, weighti] denotes that there exists a directed edge from fromi to toi with weight weighti.

# Lastly, you are given three distinct integers src1, src2, and dest denoting three distinct nodes of the graph.

# Return the minimum weight of a subgraph of the graph such that it is possible to reach dest from both src1 and src2 via a set of edges of this subgraph. In case such a subgraph does not exist, return -1.

# A subgraph is a graph whose vertices and edges are subsets of the original graph. The weight of a subgraph is the sum of weights of its constituent edges.



# Example 1:


# Input: n = 6, edges = [[0,2,2],[0,5,6],[1,0,3],[1,4,5],[2,1,1],[2,3,3],[2,3,4],[3,4,2],[4,5,1]], src1 = 0, src2 = 1, dest = 5
# Output: 9
# Explanation:
# The above figure represents the input graph.
# The blue edges represent one of the subgraphs that yield the optimal answer.
# Note that the subgraph [[1,0,3],[0,5,6]] also yields the optimal answer. It is not possible to get a subgraph with less weight satisfying all the constraints.
# Example 2:


# Input: n = 3, edges = [[0,1,1],[2,1,1]], src1 = 0, src2 = 1, dest = 2
# Output: -1
# Explanation:
# The above figure represents the input graph.
# It can be seen that there does not exist any path from node 1 to node 2, hence there are no subgraphs satisfying all the constraints.


# Constraints:

# 3 <= n <= 105
# 0 <= edges.length <= 105
# edges[i].length == 3
# 0 <= fromi, toi, src1, src2, dest <= n - 1
# fromi != toi
# src1, src2, and dest are pairwise distinct.
# 1 <= weight[i] <= 105
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# Brute Force Approach (Dijkstra – Try Every Meeting Node)

python


import heapq

class Solution:
    def minimumWeight(self, n: int, edges: List[List[int]], src1: int, src2: int, dest: int) -> int:
        graph = [[] for _ in range(n)]
        rev = [[] for _ in range(n)]

        for u, v, w in edges:
            graph[u].append((v, w))
            rev[v].append((u, w))

        def dijkstra(src, graph):
            dist = [float('inf')] * n
            dist[src] = 0
            pq = [(0, src)]

            while pq:
                d, node = heapq.heappop(pq)

                if d > dist[node]:
                    continue

                for nei, w in graph[node]:
                    nd = d + w

                    if nd < dist[nei]:
                        dist[nei] = nd
                        heapq.heappush(pq, (nd, nei))

            return dist

        d1 = dijkstra(src1, graph)
        d2 = dijkstra(src2, graph)
        d3 = dijkstra(dest, rev)

        ans = float('inf')

        for i in range(n):
            if d1[i] != float('inf') and d2[i] != float('inf') and d3[i] != float('inf'):
                ans = min(ans, d1[i] + d2[i] + d3[i])

        return ans if ans != float('inf') else -1


Optimal Approach (3 × Dijkstra + Reverse Graph)

python


import heapq

class Solution:
    def minimumWeight(self, n: int, edges: List[List[int]], src1: int, src2: int, dest: int) -> int:
        graph = [[] for _ in range(n)]
        reverse = [[] for _ in range(n)]

        for u, v, w in edges:
            graph[u].append((v, w))
            reverse[v].append((u, w))

        def dijkstra(start, adj):
            dist = [float('inf')] * n
            dist[start] = 0
            pq = [(0, start)]

            while pq:
                d, node = heapq.heappop(pq)

                if d != dist[node]:
                    continue

                for nei, weight in adj[node]:
                    new_dist = d + weight

                    if new_dist < dist[nei]:
                        dist[nei] = new_dist
                        heapq.heappush(pq, (new_dist, nei))

            return dist

        dist1 = dijkstra(src1, graph)
        dist2 = dijkstra(src2, graph)
        dist3 = dijkstra(dest, reverse)

        ans = float('inf')

        for i in range(n):
            total = dist1[i] + dist2[i] + dist3[i]
            ans = min(ans, total)

        return ans if ans != float('inf') else -1
