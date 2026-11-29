class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        # FIRST APPROACH = BFS and pass in distance to each path + compute max

        ROW, COL = len(matrix), len(matrix[0])
        dp = {}

        def dfs(r,c, prev_val):
            if r < 0 or r >= ROW or c < 0 or c >= COL or matrix[r][c] <= prev_val:
                return 0

            if (r,c) in dp:
                return dp[(r,c)]

            directions = ((1,0), (-1,0), (0,-1), (0,1))
            max_len = 1

            for dx, dy in directions:
                nx, ny = r + dx, c + dy 
                max_len = max(1 + dfs(nx, ny, matrix[r][c]), max_len)

            dp[(r,c)] = max_len
            
            return max_len

                
        for i in range(ROW):
            for j in range(COL):
                dfs(i,j,-1)

        print(dp.values())
        return max(dp.values())
                
                