from collections import defaultdict

class Solution:
    def countSum(self, arr, target):
        # code here
        n = len(arr)
        freq = defaultdict(int)
        count = 0
        
        for i in range(n - 1):
            for j in range(i + 1, n):
                temp = arr[i] + arr[j]
                count += freq[target - temp]
                
            for j in range(i):
                temp = arr[i] + arr[j]
                freq[temp] += 1
                
        return count