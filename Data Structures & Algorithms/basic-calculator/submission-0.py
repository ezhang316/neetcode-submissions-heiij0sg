class Solution:
    def calculate(self, s: str) -> int:
        
        res = 0
        s = s.replace(" ", "")

        def calc(i):

            cur_total = 0
            sign = 1
            cur_num = "0"

            while i < len(s):
                if s[i] == "(":
                    returned, i = calc(i + 1)
                    cur_total += sign * returned
                    sign = 1
                elif s[i] == ")":
                    cur_total += sign * int(cur_num)
                    return (cur_total, i)
                else:
                    if s[i] == "+":
                        cur_total += sign * int(cur_num)
                        cur_num = "0"
                        sign = 1
                    elif s[i] == "-":
                        cur_total += sign * int(cur_num)
                        cur_num = "0"
                        sign = -1
                    else:
                        cur_num += s[i]
                i += 1
            
            cur_total += sign * int(cur_num)
            return (cur_total, i)
        
        return calc(0)[0]