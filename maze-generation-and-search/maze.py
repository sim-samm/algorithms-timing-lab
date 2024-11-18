import numpy as np
import random

'''
This file will be used to generate an n x n maze.
'''

class Maze:
    def __init__(self, dim: int):
        dim = self.is_valid(dim)
        self._dim = dim
        self._maze = self.gen_rand(dim)
        self._bmaze = self.add_boarder(self._maze)
        self._amaze = self.gen_solvable(dim)
        self._maze_chars = {
            3:  "\u2550",  #0011  horizontal
            12: "\u2551",  #1100  vertical
            9:  "\u255A",  #1001  bottom-left corner
            10: "\u255D",  #1010  bottom-right corner
            5:  "\u2554",  #0101  upper-left corner
            6:  "\u2557",  #0110  upper-right corner
            14: "\u2563",  #1110  t-junction vertical left
            7:  "\u2566",  #0111  t-junction horizontal top
            13: "\u2560",  #1101  t-junction vertical right 
            11: "\u2569",  #1011  t-junction horizontal bottom
            15: "\u256C"   #1111  cross-junction (all sides)
        }
    


    #determines if dimension is an integer, forces floats to an integer
    #takes a dimension as an argument and returns an integer
    #prints error if dimension cannot be an integer
    def is_valid(self, dim) -> bool:
        try:
            dim = int(dim)
        except ValueError:
            print("maze expects integer dimension")
        return dim



    #Creates a randomized maze with n dimentions
    #Argument: dimension Returns: an n x n maze
    def gen_rand(self, dim: int) -> np.array:
        maze = np.zeros((dim, dim), dtype=int) 
        
        #walls will equal 0 and cells will equal 1
        for i in range(0,dim):
            for j in range(0,dim):
                maze[i,j] = random.randint(0,1)
        
        #Setup beginning and end
        maze[0,-1] = maze[-1,0] = 0
        
        return maze


    #Creates a solvable maze. Args: a dimension Returns: a 2D array
    def gen_solvable(self, dim: int) -> np.array:
        maze = np.ones((dim+2, dim+2), dtype=int) #start with full maze
        maze[1, -2] = maze[-2, 1] = 0  #empty start and end
        self._gen_solvable(dim+1, 1, maze) #carve out a maze
        return maze

    # def _gen_solvable(self, x: int, y: int, maze: np.array):
    #     # Directions: right, down, left, up
    #     directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    #     random.shuffle(directions)  # Shuffle to create random maze paths

    #     for dx, dy in directions:
    #         nx, ny = x + dx * 2, y + dy * 2  # Jump 2 steps to ensure a path width of 1

    #         # Check if within bounds and not yet visited
    #         if 0 < nx < maze.shape[0]-1 and 0 < ny < maze.shape[1]-1 and maze[nx, ny] == 1:
    #             maze[nx, ny] = 0  # Mark the cell as a path
    #             if nx == maze.shape[0] and ny == maze.shape[1]:
    #                 maze[nx+1, dy+1] = 0  
    #             else:
    #                 maze[x + dx, y + dy] = 0  # Mark the wall between current and new cell as path
    #             self._gen_solvable(nx, ny, maze)  # Recursively carve the maze
        
    
    def _gen_solvable(self, x_curr: int, y_curr: int, maze: np.array):
        edge = self._dim+1 #boarder
        moves = [(1, 0), (-1, 0), (0, -1), (0, 1)] #up, down, left, right
        random.shuffle(moves) #randomly choose direction to go first
        for x_dir, y_dir in moves:
            x_new, y_new = x_curr + (x_dir * 2), y_curr + (y_dir * 2) #jumps over potential wall
            if 0 < x_new < edge and 0 < y_new < edge and maze[x_new, y_new]: #check bounds
                maze[x_new, y_new] = 0
                maze[x_curr + x_dir, y_curr + y_dir] = 0
                self._gen_solvable(x_new, y_new, maze)
                
                




    #Creates a maze with a boarder for displaying
    #Args: 2D array. Ret: 2D array
    def add_boarder(self, maze: np.array) -> np.array:
        dim = len(maze)
        bmaze = np.ones((dim+2, dim+2), dtype=int)

        #Copy maze to internal
        for i in range(0,dim):
            for j in range(0,dim):
                bmaze[i+1,j+1] = maze[i,j] 
        
        return bmaze
                


    #Prints the maze with a boarder. Args: 2D array Ret: nothing
    def display(self, maze: np.array):
        #Define Locals
        dim = self._dim+2
        
        #Print Maze
        for i in range(0,dim):
            for j in range(0,dim):
                if maze[i,j]:
                    #Check Neighbors
                    up = 1 if i-1 >= 0 and maze[i-1,j] else 0
                    down = 1 if i+1 < dim and maze[i+1,j] else 0
                    left = 1 if j-1 >= 0 and maze[i, j-1] else 0
                    right = 1 if j+1 < dim and maze[i, j+1] else 0
                    #Lookup Block
                    block = (up << 3) | (down << 2) | (left << 1) | right
                    to_print = self._maze_chars.get(block)
                    #Print Block
                    if to_print is None:
                        print(" ", end='')
                    else: 
                        print(to_print, end='')
                else:
                    print(" ", end='')
            print() #newline

    def display_random(self):
        self.display(self._bmaze)
    
    def display_maze(self):
        self.display(self._amaze)

            

#Testing things
if __name__ == "__main__":
    dim = input("Enter a Dimension for the maze: ")
    maze = Maze(dim)
    maze.display_maze()