class Solution:
    def power(self, base, expo, limit):
        result = 1
        for _ in range(expo):
            result *= base
            
            if result > limit:
                return result
        return result
    
    def nthRoot(self, n, m):
        if m == 0:
            return 0
           
        if n == 1:
            return m
            
        left, right = 1, m
        while left <= right:
            mid = left + (right - left) // 2
            val = self.power(mid, n, m)
            
            if val == m:
                return mid
            elif val < m:
                left = mid + 1
            else:
                right = mid - 1
                
        return -1