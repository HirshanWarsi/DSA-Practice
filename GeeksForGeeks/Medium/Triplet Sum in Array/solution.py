class Solution:
    def hasTripletSum(self, arr, target):
        # Code Here
        n = len(arr)
        
        for i in range(n - 2):
            seen = set()
            rem_target = target - arr[i]
            
            for j in range(i + 1, n):
                needed = rem_target - arr[j]
                if needed in seen:
                    return True
                seen.add(arr[j])
                
        return False