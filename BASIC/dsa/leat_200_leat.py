class Solution:

    def dfs(self, grid, visited, row, col, total_rows, total_cols):
        if row < 0:
            return
        if row >= total_rows:
            return
        if col < 0:
            return
        if col >= total_cols:
            return
        if grid[row][col] == "0":
            return
        if visited[row][col] == True:
            return

        visited[row][col] = True

        self.dfs(grid, visited, row + 1, col, total_rows, total_cols)
        self.dfs(grid, visited, row - 1, col, total_rows, total_cols)
        self.dfs(grid, visited, row, col + 1, total_rows, total_cols)
        self.dfs(grid, visited, row, col - 1, total_rows, total_cols)

    def numIslands(self, grid: List[List[str]]) -> int:
        if len(grid) == 0:
            return 0

        total_rows = len(grid)
        total_cols = len(grid[0])

        visited = []
        for r in range(total_rows):
            row_list = []
            for c in range(total_cols):
                row_list.append(False)
            visited.append(row_list)

        island_count = 0

        for r in range(total_rows):
            for c in range(total_cols):
                if grid[r][c] == "1" and visited[r][c] == False:
                    island_count = island_count + 1
                    self.dfs(grid, visited, r, c, total_rows, total_cols)

        return island_count