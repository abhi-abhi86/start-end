def explore_island (grid, visited , row , col , total_row , toral_col):
    if row < 0:
        return 

    if rwo >= total_row:
        return 

    if col < 0 :
        return

    if col >= total_col:
        return 

    if grid [row] [col] == "0" :
        return 

    if visited [row] [col] == True:
        return 

    visited [row] [col] =True 


    
    explore_island(grid, visited, row + 1 , col , total_row, total_col)
    explore_island(grid, visited, row - 1, col, total_row, total_col)
    explore_island(grid, visited, row , col +1 , total_row , total_col)
    explore_island(grid, visited, row , col -1 , total_row, total_col)

    def count_island (grid):
        if len (grid) == 0:
            return 0 

        total_row = len (grid)
        total_col = len (grid [0])


        visited = [ ]

        for r in range(total_row):
            row_list = [] 
            for c in range(total_col)

