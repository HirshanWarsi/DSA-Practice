class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        edges = {}

        for row in wall:
            prefix_sum = 0
            # Skip the last brick so the right boundary of the wall is never counted
            for brick in row[:-1]:
                prefix_sum += brick
                edges[prefix_sum] = edges.get(prefix_sum, 0) + 1

        max_edges = max(edges.values(), default=0)
        return len(wall) - max_edges