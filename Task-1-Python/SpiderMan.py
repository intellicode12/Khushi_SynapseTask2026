# Spider-Man and the Maximum Web Strike

def find_best_web(grid, m):

    n = len(grid)
    max_criminals = -1
    best_row = 0
    best_col = 0

    
    for row in range(n - m + 1):
        for col in range(n - m + 1):

            count = 0

            
            for i in range(row, row + m):
                for j in range(col, col + m):

                    if grid[i][j] == 1:
                        count += 1

            
            if count > max_criminals:
                max_criminals = count
                best_row = row
                best_col = col

    
    criminal_coordinates = []

    for i in range(best_row, best_row + m):
        for j in range(best_col, best_col + m):

            if grid[i][j] == 1:

                
                x = j
                y = n - 1 - i

                criminal_coordinates.append((x, y))

       
    launch_x = best_col + m // 2
    launch_y = n - 1 - (best_row + m // 2)

    return launch_x, launch_y, max_criminals, criminal_coordinates


grid = [
    [1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1],
    [1, 1, 0, 1, 1],
    [1, 0, 1, 1, 0],
    [0, 1, 0, 1, 1]
]

m = 3

x, y, maximum, coordinates = find_best_web(grid, m)

print("Best launch coordinate:", (x, y))
print("Maximum criminals captured:", maximum)
print("Coordinates of criminals:", coordinates)