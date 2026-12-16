class Solution:
    def digitSum(self, num: int) -> int:
        ans = 0
        while num > 0:
            ans += num % 10
            num //= 10
        return ans

    def countPairs(self, nums: list[int], d: int) -> int:
        n = len(nums)
        hashmap = {}
        count = 0
        pre_digit_sum = [self.digitSum(num) for num in nums]
            
        for j in range(d, n):
            left_sum = pre_digit_sum[j - d]
            hashmap[left_sum] = hashmap.get(left_sum, 0) + 1

            curr_sum = pre_digit_sum[j]
            count += hashmap.get(curr_sum, 0)

        return count