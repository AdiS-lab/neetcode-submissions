class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        t, b  = 0, len(matrix) - 1 
        l, r = 0, len(matrix[0]) - 1

        i, j = 0, 0
        res = []

        while t <= b and l <= r:

            for j in range(l, r + 1): # move right
                res.append(matrix[i][j])
            t += 1

            print(f"{t=} and {b=}")

            for i in range(t, b + 1): # move down
                res.append(matrix[i][j])
            r -= 1

            if t <= b:
                for j in range(r, l-1, -1): # move left
                    res.append(matrix[i][j])
                b -= 1
                
            if l <= r:
                for i in range(b, t-1, -1): # move up
                    res.append(matrix[i][j])
                l += 1

        return res


'''

central idea = keep top, bottom, left and right



'''