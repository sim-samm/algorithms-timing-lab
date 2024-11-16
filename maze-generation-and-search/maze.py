import numpy as np
import random

'''
This file will be used to generate an n x n maze.
'''

class Maze:
    def __init__(self, dim: int):
        dim = self.is_valid(dim)
        self._dim = dim
        self._maze = self.gen_maze(dim)
    
    #determines if dimension is an integer, forces floats to an integer
    #takes a dimension as an argument and returns an integer
    #prints error if dimension cannot be an integer
    def is_valid(self, dim) -> bool:
        try:
            dim = int(dim)
        except ValueError:
            print("maze expects integer dimension")
        return dim

    #Creates a maze with n dimentions
    #Argument: dimension Returns: an n x n maze
    def gen_maze(self, dim: int) -> np.array:
        maze = np.zeros((dim, dim), dtype=int) 
        
        #walls will equal 0 and cells will equal 1
        for i in range(0,dim):
            for j in range(0,dim):
                maze[i,j] = random.randint(0,1)
        
        return maze
                
    
    #Prints a horizontal boandary for the given length
    def print_wide(self, len: int) -> None:
        for i in range(0, len):
            print("-",end='')
        print()

    #Prints a internal horizontal boandary for the given length
    def print_internal(self, len: int) -> None:
            print("|",end='') #left boarder
            for i in range(0, len):
                print("-",end='')
            print("|")

    #Prints the maze with a boarder. Args: none Ret: nothing
    def display(self):
        #Defin Locals
        dim = self._dim 
        maze = self._maze
        
        #Print Maze
        self.print_wide(dim+2) #Top Boarder
        for i in range(0,dim):
            if i != 0:
                self.print_internal(dim)
            print("|",end='') #left boarder
            for j in range(0,dim):
                if maze[i,j]:
                    print("|",end='')
                else:
                    print(" ",end='')
            print("|") #right boarder
            if i != dim-1:
                self.print_internal(dim)

        #Bottom Boarder
        self.print_wide(dim+2) #Top Boarder


if __name__ == "__main__":
    dim = input("Enter a Dimension for the maze: ")
    maze = Maze(dim)
    # maze = Maze(1)
    maze.display()