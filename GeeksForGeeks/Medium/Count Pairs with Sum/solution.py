class Solution:
    def countPairs(self, arr, target):
        #code here
        count = 0
        freq = {}
        
        for i in range(len(arr)):
            if (target - arr[i]) in freq:
                count += freq[target - arr[i]]
            freq[arr[i]] = freq.get(arr[i], 0) + 1
            
        return count