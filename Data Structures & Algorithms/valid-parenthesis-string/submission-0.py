class Solution:
    def checkValidString(self, s: str) -> bool:
        memo = {}
        def backtrack(i, o):
            if o < 0:
                return False

            if i == len(s) and o == 0:
                return True

            if i == len(s):
                return False
            
            if (i,o) in memo:
                return memo[i,o]

            res = False

            if s[i] == '(':
                res = backtrack(i + 1, o + 1)
            elif s[i] == ')':
                res = backtrack(i + 1, o - 1)
            else:
                res = backtrack(i + 1, o + 1) or backtrack(i + 1, o - 1) or backtrack(i + 1, o)
            
            memo[i, o] = res
            
            return res

        return backtrack(0, 0)
            