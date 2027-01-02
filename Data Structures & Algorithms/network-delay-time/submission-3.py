class Solution:
    def networkDelayTime(self, times, n, k):

        # Step 1: Build adjacency list
        graph = [[] for _ in range(n + 1)]

        for u, v, w in times:
            graph[u].append((v, w))

        # Step 2: Initialize distance array
        dist = [float('inf')] * (n + 1)
        dist[k] = 0

        # Step 3: Initialize min heap
        minHeap = [(0, k)]

        # Step 4: Apply Dijkstra
        while minHeap:

            weight, node = heapq.heappop(minHeap)

            # Skip outdated entries
            if weight > dist[node]:
                continue

            # Explore neighbours
            for nei, edge_weight in graph[node]:

                new_dist = weight + edge_weight

                # Relaxation
                if new_dist < dist[nei]:

                    dist[nei] = new_dist

                    heapq.heappush(minHeap, (new_dist, nei))

        # Step 5: Find maximum shortest distance
        ans = max(dist[1:])

        # If any node is unreachable
        if ans == float('inf'):
            return -1

        return ans