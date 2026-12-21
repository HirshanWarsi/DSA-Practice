class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        count = Counter(arr1)
        result = []

        for num in arr2:
            result.extend([num] * count[num])
            del count[num]

        for num in sorted(count.keys()):
            result.extend([num] * count[num])

        return result