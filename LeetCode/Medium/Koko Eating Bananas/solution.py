from typing import List

class Solution:
    def check(self, k: int, piles: list[int], h:int) -> bool:
        sum_val = 0
        for i in range(len(piles)):
            if piles[i] % k == 0:
                sum_val += piles[i] // k
            else:
                sum_val += (piles[i] // k) + 1
        return sum_val <= h

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        max_val = max(piles)
        left = 1
        right = max_val
        u = 1
        answer = -1

        while left <= right and u == 1:
            mid = left + (right - left) // 2
            if  not self.check(mid, piles, h):
                left = mid + 1
            else:
                if mid == 1:
                    answer = 1
                    u = 0
                elif not self.check(mid - 1, piles, h):
                    answer = mid
                    u = 0
                else:
                    right = mid - 1

        return answer