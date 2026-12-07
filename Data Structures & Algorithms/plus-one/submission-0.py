class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:

        digits.reverse()
        i = 0
        while i < len(digits):
            if digits[i] == 9:
                digits[i] = 0
                i += 1
            else:
                digits[i] += 1
                break         

        if digits[-1] == 0:
            digits.append(1)
        
        digits.reverse()
        return digits
