class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [0] * n
        pref[1] = nums[0] - nums[1]
        d = max(nums[1], nums[0])
        r = 0

        for i in range(2, n):
            pref[i] = max(pref[i - 1], d - nums[i])
            possible = nums[i] * pref[i - 1]
            r = max(r, possible)
            d = max(d, nums[i])

        return r