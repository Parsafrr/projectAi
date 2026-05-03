import numpy as np

# Initialize the grid and CSP variables
grid = np.zeros((9, 9), np.int8)
variable = [(i, j) for i in range(9) for j in range(9)]
domain = {1, 2, 3, 4, 5, 6, 7, 8, 9}

# Fill the first row with an initial state
grid[0] = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# grid[1] = [4,5,6,7,8,9,1,2,3]


class CSP:
    def __init__(self, grid, variable, domain):
        self.grid = grid
        self.variable = variable
        self.domain = domain

    def consistent(self, grid):
        def consistent_region(grid):
            for row in range(3):
                for col in range(3):
                    fgrid = np.reshape(grid[row*3:row*3+3, col*3:col*3+3], 9)
                    for i in range(1, 10):
                        if list(fgrid).count(i) > 1:
                            return False
            return True

        def consistent_rowAndCol(grid):
            for row in grid:
                for i in range(1, 10):
                    if list(row).count(i) > 1:
                        return False
            for col in np.transpose(grid):
                for i in range(1, 10):
                    if list(col).count(i) > 1:
                        return False
            return True
        return consistent_rowAndCol(grid) and consistent_region(grid)

    def backtracking_search(self):
        return self.recursive_backtracking(self.grid)

    def recursive_backtracking(self, grid):
        # Find the next empty cell
        empty_cell = next(
            (var for var in self.variable if grid[var] == 0), None)
        if not empty_cell:  # If no empty cells, solution is complete
            return grid

        row, col = empty_cell
        for value in self.domain:
            grid[row, col] = value  # Assign value to the cell
            if self.consistent(grid):  # Check consistency
                result = self.recursive_backtracking(grid)
                print(result)
                if result is not False:  # If solution is found
                    return result
            grid[row, col] = 0  # Revert assignment (backtrack)

        return False  # No solution found


# Create the CSP object and solve the Sudoku
sudoku = CSP(grid, variable, domain)
solution = sudoku.backtracking_search()

# Print the solution
print("Solution:")
print(solution)
