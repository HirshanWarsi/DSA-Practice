class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n = len(nums)
        result= []
        unique_quads = set()
        hashmap = {}

        for i in range(n - 3):
            for j in range(i + 1, n - 2):
                for l in range(j + 2, n):
                    hashmap[nums[l]] = hashmap.get(nums[l], 0) +1
                
                for k in range(j + 1, n - 1):
                    needed = target - (nums[i] + nums[j] + nums[k])
                    if hashmap.get(needed, 0) > 0:
                        quad = tuple(sorted([nums[i], nums[j], nums[k], needed]))
                        unique_quads.add(quad)

                    if k + 1 < n:
                        hashmap[nums[k + 1]] -= 1

        result = [list(q) for q in unique_quads]
        return result