class Solution:
    def firstCompleteIndex(self, arr: List[int], mat: List[List[int]]) -> int:
        hashmap = {}
        rows = len(mat)
        cols = len(mat[0])
        ans = float("inf")

        for i in range(len(arr)):
            hashmap[arr[i]] = i

        for i in range(rows):
            count = 0
            for j in range(cols):
                count = max(count, hashmap[mat[i][j]])
            ans = min(ans, count)

        for i in range(cols):
            count = 0
            for j in range(rows):
                count = max(count, hashmap[mat[j][i]])
            ans = min(ans, count)
        
        return ans