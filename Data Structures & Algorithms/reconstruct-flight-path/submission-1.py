class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        
        adj = defaultdict(list)

        for s, d in sorted(tickets)[::-1]:
           adj[s].append(d)
        
        res = []
        def dfs(s):
            while adj[s]:
                d = adj[s].pop()
                dfs(d)
            res.append(s)

        dfs("JFK")
        return res[::-1]

            

            
