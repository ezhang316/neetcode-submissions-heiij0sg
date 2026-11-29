class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()

        cur = n

        while cur != 1:
            if cur in seen:
                return False
            
            seen.add(cur)

            s = str(cur)
            total = 0
            for d in s:
                total += int(d) ** 2
            cur = total

        return True