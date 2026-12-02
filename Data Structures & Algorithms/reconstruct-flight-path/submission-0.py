class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        
        g = defaultdict(lambda: defaultdict(int))

        for s, d in tickets:
           g[s][d] += 1
        
        seen = set()
        res = []
        def dfs(cur, itinerary):
            completed = True
            for d in g.values():
                if set(d.values()) != {0}:
                    completed = False
                    break
            
            if completed:
                return True
            
            if set(g[cur].values()) == {0}:
                return False

            for d in sorted(g[cur].keys()):
                if g[cur][d] == 0:
                    continue
                itinerary.append(d)
                g[cur][d] -= 1
                if dfs(d, itinerary):
                    nonlocal res
                    res = itinerary
                    return True
                itinerary.pop()
                g[cur][d] += 1
            
            return False
        
        dfs("JFK", ["JFK"])
        return res

            

            