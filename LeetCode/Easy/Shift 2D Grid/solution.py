class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m = len(grid)
        n = len(grid[0])

        flat = []
        for i in range(m):
            for j in range(n):
                flat.append(grid[i][j])

        total = m * n
        k = k % total

        shifted = [0] * total
        for i in range(total):
            new_index = (i + k) % total
            shifted[new_index] = flat[i]

        result = []
        idx = 0
        for i in range(m):
            row = []
            for j in range(n):
                row.append(shifted[idx])
                idx += 1
            result.append(row)

        return result