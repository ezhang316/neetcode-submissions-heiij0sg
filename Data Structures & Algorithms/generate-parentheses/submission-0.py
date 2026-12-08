class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        
        res = []

        def rec(n, c, current):
            if n == 0 and c == 0:
                res.append(current)
                return
            
            if n == 0:
                rec(n, c - 1, current + ')')
            elif c == 0:
                rec(n - 1, c + 1, current + '(')
            else:
                rec(n, c - 1, current + ')')
                rec(n - 1, c + 1, current + '(')
        
        rec(n, 0, "")
        return res
