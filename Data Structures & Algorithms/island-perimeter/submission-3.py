class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        perimeter = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    perimeter += (i + 1 >= rows or grid[i+1][j] == 0)
                    perimeter += (i - 1 < 0 or grid[i-1][j] == 0)                  
                    perimeter += (j + 1 >= cols or grid[i][j + 1] == 0)  
                    perimeter += (j - 1 < 0 or grid[i][j-1] == 0)
        return perimeter