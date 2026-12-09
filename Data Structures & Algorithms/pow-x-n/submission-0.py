class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        
        memo = {}

        def calc(x, n):
            if (x,n) in memo:
                return memo[x,n]
            if n == 0:
                return 1
            if n == 1:
                return x 

            res = calc(x, n//2) * calc(x, n//2)

            if n % 2 == 1:
                res *= x

            memo[x,n] = res

            return res

        if n < 0:
            return 1/calc(x, -n)
        
        return calc(x, n)
            