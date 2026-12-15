class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        
        seen = set()
        set_list = set(wordList)

        queue = deque()
        queue.append(beginWord)
        seen.add(beginWord)

        alphabet = ['a','b','c','d','e','f','g','h','i','j','k', 'l', 'm', 'n', 'o','p','q','r','s','t', 'u', 'v', 'w', 'x', 'y', 'z']
        res = 1
        while queue:
            new_queue = deque()

            while queue:
                cur = queue.popleft()

                if cur == endWord:
                    return res

                for i in range(len(cur)):
                    for c in alphabet:
                        candidate = cur[:i] + c + cur[i + 1:]
                        if candidate in set_list and candidate not in seen:
                            new_queue.append(candidate)
                            seen.add(candidate)
            res += 1
            queue = new_queue
        
        return 0

