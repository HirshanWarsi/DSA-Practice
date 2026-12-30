class Solution:
    
    def minimumDistanceAtleastMid(self, mid, k, arr):
        last_position = arr[0]
        k -= 1
        
        for i in range(1, len(arr)):
            curr_position = arr[i]
            if curr_position - last_position >= mid:
                k -= 1
                last_position = curr_position
                
            if k == 0:
                return True
                
        return False
    
    def aggressiveCows(self, arr, k):
        # code here
        arr.sort()
        n = len(arr)
        left = 1
        right = arr[n - 1] - arr[0]
        answer = 0
        
        while left <= right:
            mid = left + (right - left) // 2
            if self.minimumDistanceAtleastMid(mid, k, arr):
                answer = mid
                left = mid + 1
            else:
                right = mid - 1
                
        return answer