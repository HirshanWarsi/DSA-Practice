class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        if p == 0:
            return 0

        nums.sort()
        n = len(nums)
        left = 0
        right = nums[-1] - nums[0]
        ans = right

        while left <= right:
            mid = left + (right - left) // 2
            
            count = 0
            i = 0
            while i < n - 1:
                if nums[i + 1] - nums[i] <= mid:
                    count += 1
                    i += 2
                else:
                    i += 1

            if count >= p:
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return ans