class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        freq = {}

        for a, b in dominoes:
            key = (min(a, b), max(a, b))
            freq[key] = freq.get(key, 0) + 1

        pairs = 0
        for k in freq.values():
            pairs += k * (k - 1) // 2

        return pairs