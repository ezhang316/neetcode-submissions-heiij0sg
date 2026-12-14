class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        
        g = defaultdict(list)

        for u, v, w in times:
            heapq.heappush(g[u], (w, v))
        
        seen = set()

        times = [math.inf for _ in range(n)]

        queue = []

        def dfs(u, time):
            
            seen.add(u)

            times[u - 1] = min(times[u - 1], time)

            for w, v in g[u]:
                times[v - 1] = min(times[v - 1], time + w)
                heapq.heappush(queue, (w + time, v))
            
            while queue:
                w, v = heapq.heappop(queue)
                if v not in seen:
                    dfs(v, w)
        
        dfs(k, 0)

        res = max(times)

        return res if res != math.inf else -1