class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        points = set()
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if not matrix[r][c]:
                    points.add((r,c))

        for i, j in points:

            matrix[i][:] = [0] * len(matrix[0]) # set rows to 0
            for i in range(len(matrix)): # set cols to 0
                matrix[i][j] = 0         