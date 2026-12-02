class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return 0
        
        pref = [0] * n
        pref[1] = nums[0] - nums[1]
        r = 0
        v = float('-inf')

        for k in range(2, n):
            g = pref[k - 1]
            
            i = k - 1
            while i >= 0:
                g = max(g, nums[i] - nums[k])
                g = max(g, v)
                i -= 1

            pref[k] = g

            vl = pref[k - 1] * nums[k]
            r = max(r, vl)

        return r