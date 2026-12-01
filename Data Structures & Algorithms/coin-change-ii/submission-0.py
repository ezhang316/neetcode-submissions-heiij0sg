class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        memo = {}
        def combs(i, target):
            if (i, target) in memo:
                return memo[i,target]

            if target == 0:
                return 1
            
            if i == len(coins) or target < 0:
                return 0

            memo[i, target] = combs(i, target - coins[i]) + combs(i + 1, target)
            return memo[i,target]
        return combs(0, amount)
            