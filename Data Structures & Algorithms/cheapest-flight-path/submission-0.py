class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        
        if not flights:
            return -1

        flight_graph = defaultdict(list)
        for s, d, c in flights:
            flight_graph[s].append((d, c))
        
        memo = {}

        def dfs(s, k):
            if s == dst:
                return 0

            if k < 0:
                return math.inf
            
            if (s, k) in memo:
                return memo[s,k]
                        
            
            smallest_cost = math.inf
            for d, c in flight_graph[s]:
                smallest_cost = min(smallest_cost, dfs(d, k - 1) + c)
            
            memo[(s, k)] = smallest_cost
            
            return smallest_cost
        
        res = dfs(src, k)
        return res if res != math.inf else -1    
