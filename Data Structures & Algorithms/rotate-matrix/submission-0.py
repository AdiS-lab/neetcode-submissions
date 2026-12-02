class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ROWS  = len(matrix)

        for r in range(1, ROWS):
            for c in range(r+1):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        
        print(f"matrix transform: {matrix=}")
        print(f"{matrix[1]}")

        for i in range(ROWS):
            matrix[i] = matrix[i][::-1]




'''

rotate in place  = A T
and then invert

1 2 
3 4

1 3
2 4

3 1 
4 2 

'''
        