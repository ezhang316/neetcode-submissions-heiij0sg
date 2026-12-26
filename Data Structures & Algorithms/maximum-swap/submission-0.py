class Solution:
    def maximumSwap(self, num: int) -> int:
        nums = str(num)
        digits = set(list(nums))

        i = 0
        while i < len(nums):

            while i < len(nums) and nums[i] == 9:
                i += 1
            largest, index = "0", 0
            for j in range(len(nums) - 1, i, -1):
                if nums[j] > nums[i] and nums[j] > largest:
                    largest = nums[j]
                    index = j
            if largest != "0":
                s = list(nums)
                s[i], s[index] = s[index], s[i]
                return int("".join(s))
            i += 1

        return num

        
