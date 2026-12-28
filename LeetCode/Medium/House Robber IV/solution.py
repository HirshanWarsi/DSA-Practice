class Solution:
    def canRob(self, nums: list[int], k: int, cap: int) -> bool:
        count = 0
        i = 0
        n = len(nums)

        while i < n:
            if nums[i] <= cap:
                count += 1
                if count >= k:
                    return True
                i += 2
            else:
                i += 1

        return False

    def minCapability(self, nums: List[int], k: int) -> int:
        left = min(nums)
        right = max(nums)
        ans = right

        while left <= right:
            mid = left +(right - left) // 2
            
            if self.canRob(nums, k, mid):
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return ans