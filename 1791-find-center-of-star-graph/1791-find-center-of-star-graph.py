class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        left = edges[0][0]
        right = edges[0][1]

        if left in edges[1]:
            return left
        else:
            return right