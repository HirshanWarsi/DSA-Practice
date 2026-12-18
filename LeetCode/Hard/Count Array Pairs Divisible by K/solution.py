class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        gcd_freq = {}
        pairs = 0

        for num in nums:
            g2 = math.gcd(num, k)

            for g1, freq in gcd_freq.items():
                if (g1 * g2) % k == 0:
                    pairs += freq
            gcd_freq[g2] = gcd_freq.get(g2, 0) + 1

        return pairs