class Solution:
    
    def lessThanEqual(self, arr: list[int], k: int, mid) -> bool:
        count = 1
        page_sum = 0
        
        for pages in arr:
            if page_sum + pages > mid:
                count += 1
                page_sum = pages
            else:
                page_sum += pages
                
        return count <= k
        
    def findPages(self, arr: list[int], k: int) -> int:
        # code here
        if k > len(arr):
            return -1
            
        left = max(arr)
        right = sum(arr)
        res = -1
        
        while left <= right:
            mid = left + (right - left) // 2
            
            if self.lessThanEqual(arr, k, mid):
                res = mid
                right = mid - 1
            else:
                left = mid + 1
                
        return res