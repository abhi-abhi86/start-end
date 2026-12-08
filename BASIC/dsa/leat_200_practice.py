def explore_island(grid, visited, row , col, total_rows, total_col):
    
    if row < 0:
        return 
    
    if row >= total_rows:
        return
    
    if col < 0:
        return 
    
    if col >= total_col:
        return 
    
    if grid[row][col] == 0  :
        return     
    
    if visited [row][col] ==True:
        return 
    
    visited [row][col] = True
    
    
    explore_island(grid, visited, row +1 , col, total_rows, total_col)
    explore_island(grid, visited, row -1 , col, total_rows, total_col)
    explore_island(grid, visited, row, col +1 , total_rows, total_col)
    explore_island(grid, visited, row, col -1, total_rows, total_col)
    
    
    def count_islands(grid):
        if len (grid) == 0 :
            return 
    
        total_rows = len(grid)
        total_col = len(grid[0])
    
        visited = []
        for r in range(total_rows):
            row_list.append(False)
        
        