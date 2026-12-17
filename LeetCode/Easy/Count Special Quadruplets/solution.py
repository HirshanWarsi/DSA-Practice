class Solution:
    def countQuadruplets(self, nums: list[int]) -> int:
        n = len(nums)
        hashmap = defaultdict(int)
        count = 0

        for b in range(n - 3, 0, -1):
            c = b + 1
            for d in range(c + 1, n):
                hashmap[nums[d] - nums[c]] += 1
            
            for a in range(b):
                count += hashmap[nums[a] + nums[b]]

        return count