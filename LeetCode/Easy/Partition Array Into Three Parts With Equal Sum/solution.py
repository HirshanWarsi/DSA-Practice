class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        total_sum = sum(arr)

        if total_sum % 3 != 0:
            return False
        
        target = total_sum // 3
        curr_sum = 0
        count = 0

        for num in arr:
            curr_sum += num
            if curr_sum == target:
                count += 1
                curr_sum = 0

        return count >= 3