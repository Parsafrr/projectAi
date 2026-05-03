import numpy as np
import random

grid = np.zeros((9,9),np.int8)

variable = [(i,j) for i in range(9) for j in range(9) ]
domain = {1,2,3,4,5,6,7,8,9}


grid[0,0] = 1
grid[0,1] = 2
grid[0,2] = 3
grid[0,3] = 4
grid[0,4] = 5
grid[0,5] = 6
grid[0,6] = 7
grid[0,7] = 8
grid[0,8] = 9


class CSP:
    def __init__(self,grid , variable, domain):
        self.grid = grid
        self.variable = variable
        self.domain = domain
        self.size = np.shape(grid)
        self.unassigned_variable = variable.copy()
        self.assigned_variable = []

    def consistent(self,grid):
        def consistent_region(grid):
            for row in range(3):
                for col in range(3):
                    fgrid = np.reshape(grid[row*3:row*3+3,col*3:col*3+3],9)
                    for i in range(1,10):
                        if list(fgrid).count(i) > 1:
                            return False
            return True

        def consistent_rowAndCol(grid):
            for row in grid:
                for i in range(1,10):
                    if list(row).count(i) > 1:
                        return False
            for col in np.transpose(grid):
                for i in range(1,10):
                    if list(col).count(i) > 1:
                        return False
            return True
        return consistent_rowAndCol(grid) and consistent_region(grid)

       
    
    def backTracking_search(self):
        return self.recursive_backtracking(self.grid,self.unassigned_variable,self.assigned_variable)

    def recursive_backtracking(self,grid,unassigned_variable,assigned_variable):
        if len(assigned_variable) == 81:
            return grid

        var = unassigned_variable.pop()
        assigned_variable.append(var)
        
        
        for value in self.domain:
            grid[var[0],var[1]] = value
            if self.consistent(grid):
                result = self.recursive_backtracking(grid,unassigned_variable,assigned_variable)
                print(result)
                if not isinstance(result,bool) :
                    return result
                self.unassigned_variable.append(self.assigned_variable.pop())
                grid[var[0],var[1]] = 0
        return False


        
    # def select_unassigned_variable(self,unassigned_variable,assigned_variable):
    #     var = unassigned_variable.pop()
    #     # print(self.grid,len(self.unassigned_variable))
    #     assigned_variable.append(var)
    #     return var
        
        
sudoku = CSP(grid,variable,domain)



# print(sudoku.constraints())
print(sudoku.backTracking_search())
# print(sudoku.variable)