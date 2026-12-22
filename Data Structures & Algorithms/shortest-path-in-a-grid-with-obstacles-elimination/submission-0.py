class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
    
        m, n = len(grid), len(grid[0])

        q = deque()
        q.append((0,(0,0,k)))
        seen = set((0,0,k))

        while q:
            steps, (x, y, r) = q.popleft()

            if x == m - 1 and y == n - 1:
                return steps
            
            for new_x, new_y in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
                if 0 <= new_x < m and 0 <= new_y < n:
                    new_r = r - grid[new_x][new_y]
                    new_state = (new_x, new_y, new_r)
                    if new_r >= 0 and new_state not in seen:
                        seen.add(new_state)
                        q.append((steps + 1, new_state))
        
        return -1