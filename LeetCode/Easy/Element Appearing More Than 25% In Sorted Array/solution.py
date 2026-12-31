class Solution:
        
    def findFirst(self, arr: list[int], target: int) -> int:
        left = 0
        right = len(arr) - 1
        ans = -1

        while left <= right:
            mid = left + (right - left) // 2
            if arr[mid] == target:
                ans = mid
                right = mid - 1
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid
        return ans

    def findLast(self, arr: list[int], target: int) -> int:
        left = 0
        right = len(arr) - 1
        ans = -1

        while left <= right:
            mid = left + (right - left) // 2
            if arr[mid] == target:
                ans = mid
                left = mid + 1
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return ans


    def findSpecialInteger(self, arr: list[int]) -> int:
        n = len(arr)
        quarter = n // 4

        for i in [n // 4, n // 2, 3 * n // 4]:
            candidate = arr[i]
            first = self.findFirst(arr, candidate)
            last = self.findLast(arr, candidate)
            if last - first + 1 > quarter:
                return candidate

        return -1