class Solution:
    # def leastInterval(self, tasks: list[str], n: int) -> int:
        
    #     counts = Counter(tasks)

    #     res = 0

    #     while counts:
    #         keys = list(counts.keys())
    #         values = list(counts.values())
    #         for i in range(n + 1):
    #             if not counts:
    #                 return res
    #             if i < len(keys) and values[i] > 0:
    #                 counts[keys[i]] -= 1
    #                 if counts[keys[i]] == 0:
    #                     del counts[keys[i]]
    #             res += 1
    #         sorted(counts)
    #     return res
    def leastInterval(self, tasks, n):
        counts = Counter(tasks).values()
        max_c = max(counts)
        num_max = sum(1 for c in counts if c == max_c)
        return max(len(tasks), (max_c - 1) * (n + 1) + num_max)
