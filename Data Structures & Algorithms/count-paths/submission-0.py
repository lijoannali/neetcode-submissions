class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        matrix = [[-1 for _ in range(n)] for _ in range(m)]
        matrix[m-1][n-1] = 1
        return self.count_paths(0, 0, m, n, matrix)

    def count_paths(self, x, y, m, n, matrix): 
        if x >= m or y >= n:
            return 0 # even dead ends need to return a value
        if matrix[x][y] != -1: 
            return matrix[x][y] #return cached counts
        if x == m-1 and y == n-1:
            return 1 #return 1 bc at the end, there is only 1 way to get there
        matrix[x][y] = self.count_paths(x+1, y, m, n, matrix) + self.count_paths(x, y+1, m, n, matrix) #returns/captures all the ways we collect from subpaths 
        return matrix[x][y]
