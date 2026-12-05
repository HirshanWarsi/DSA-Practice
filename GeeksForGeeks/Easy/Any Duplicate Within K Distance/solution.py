class Solution:
    def checkWithinK(self, arr: list[int], k: int) -> bool:
        # code here
        s = set()
        
        for i in range(len(arr)):
            if arr[i] in s:
                return True
                
            s.add(arr[i])
            
            if i >= k:
                s.remove(arr[i - k])
        return False