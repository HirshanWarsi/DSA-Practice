class Solution:
    
    def upperBound(self, arr, target):
        left = 0
        right = len(arr) - 1
        ans = len(arr)
        
        while left <= right:
            mid = left + (right - left) // 2
            
            if arr[mid] > target:
                ans = mid
                right = mid - 1
            else:
                left = mid + 1
                
        return ans
    
    def countLessEq(self, a, b):
        # code here
        b.sort()
        result = []
        
        for i in a:
            result.append(self.upperBound(b, i))
            
        return result