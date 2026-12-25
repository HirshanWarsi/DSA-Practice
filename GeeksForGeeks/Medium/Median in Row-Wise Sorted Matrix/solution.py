from bisect import bisect_right


class Solution:

  def median(self, mat: list[list[int]]) -> int:
    r = len(mat)
    c = len(mat[0])

    # Search range bounded by the global min and max of the matrix
    low = min(row[0] for row in mat)
    high = max(row[-1] for row in mat)

    # Number of elements that must be <= the median
    required = (r * c) // 2 + 1

    while low <= high:
      mid = low + (high - low) // 2

      # Count total elements in the matrix <= mid
      count = 0
      for row in mat:
        count += bisect_right(row, mid)

      if count < required:
        low = mid + 1
      else:
        high = mid - 1

    return low
