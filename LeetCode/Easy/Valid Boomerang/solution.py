class Solution:
    def isBoomerang(self, points: list[list[int]]) -> bool:
        p1, p2, p3 = points

        if p1 == p2 or p2 == p3 or p3 == p1:
            return False

        return (p2[1] - p1[1]) * (p3[0] - p1[0]) != (p3[1] - p1[1]) * (p2[0] - p1[0])