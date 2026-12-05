class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        remainder = {0: - 1}
        sum_value = 0

        for i, num in enumerate(nums):
            sum_value += num
            r = sum_value % k
            if r not in remainder:
                remainder[r] = i
            elif i - remainder[r] > 1:
                return True

        return False