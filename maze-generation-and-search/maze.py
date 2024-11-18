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
            4:  "\u2551",  #0100  vertical
            8:  "\u2551",  #1000  vertical
            12: "\u2551",  #1100  vertical
            1:  "\u2550",  #0001  horizontal
            2:  "\u2550",  #0010  horizontal
            3:  "\u2550",  #0011  horizontal
            9:  "\u255A",  #1001  bottom-left corner
            10: "\u255D",  #1010  bottom-right corner
            5:  "\u2554",  #0101  upper-left corner
            6:  "\u2557",  #0110  upper-right corner
            7:  "\u2566",  #0111  t-junction horizontal top
            14: "\u2563",  #1110  t-junction vertical left
            11: "\u2569",  #1011  t-junction horizontal bottom
            13: "\u2560",  #1101  t-junction vertical right 
            15: "\u256C"   #1111  cross-junction (all sides)
        }
        self._is_diag = {
            18:  1,  #1001 * 0010  bottom-left corner
            10:  1,  #1010 * 0001  bottom-right corner
            40:  1,  #0101 * 1000  upper-left corner
            24:  1,  #0110 * 0100  upper-right corner
            21:  1,  #0111 * 0011 t-junction horizontal top
            121: 1,  #1011 * 1100 t-junction horizontal bottom
            65:  1,  #1101 * 0101 t-junction vertical right 
            182: 1,  #1110 * 1010 t-junction vertical left
            225: 1   #1111 * 1111 cross-junction (all sides)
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
        mod_dim = (dim * 2) - 1 #to simmulate walls
        maze = np.zeros((mod_dim, mod_dim), dtype=int) 
        
        #walls will equal 0 and cells will equal 1
        for i in range(0,mod_dim):
            for j in range(1,mod_dim,2): #mark vertical walls
                maze[i,j] = random.randint(0,1)
        for i in range(1,mod_dim,2):
            for j in range(0,mod_dim): #mark horizontal walls
                maze[i,j] = random.randint(0,1)
        
        #Setup beginning and end
        maze[0,-1] = maze[-1,0] = 0
        
        return self.rm_diagonals(maze)



    #Remove diagonals from the maze
    #Args: 2D array. Returns: 2D array
    def rm_diagonals(self, maze: np.array) -> np.array:
        dim = maze.shape[1]
        for i in range(0,dim):
            for j in range(0,dim):
                if not maze[i,j]:
                    #Check Diagnols
                    t_left = 1 if i-1 >= 0 and j-1 >= 0 and not maze[i-1, j-1] else 0 
                    t_right = 1 if i-1 >= 0 and j+1 >= 0 and not maze[i-1, j+1] else 0 
                    b_left = 1 if i-1 >= 0 and j+1 >= 0 and not maze[i-1, j+1] else 0 
                    b_right = 1 if i+1 >= 0 and j+1 >= 0 and not maze[i+1, j+1] else 0 
                    diag =  (t_left << 3) | (t_right << 2) | (b_left << 1) | b_right
                    #Check Neighbors
                    up = 1 if i-1 >= 0 and maze[i-1,j] else 0
                    down = 1 if i+1 < dim and maze[i+1,j] else 0
                    left = 1 if j-1 >= 0 and maze[i, j-1] else 0
                    right = 1 if j+1 < dim and maze[i, j+1] else 0
                    block = (up << 3) | (down << 2) | (left << 1) | right
                    combined = block * diag
                    lookup = self._is_diag.get(combined)
                    #Set bit
                    if lookup is not None:
                        maze[i,j] = 1
        return maze



    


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



    #Creates a solvable maze. Args: a dimension Returns: a 2D array
    def gen_solvable(self, dim: int) -> np.array:
        maze = np.ones((dim+2, dim+2), dtype=int) #start with full maze
        maze[1, -2] = maze[-2, 1] = 0  #empty start and end
        self._gen_solvable(dim+1, 1, maze) #carve out a maze
        # maze[:, -1] = maze[-1, :] = maze[0, :] = 1 #redraw border
        return maze

    def _gen_solvable(self, x_curr: int, y_curr: int, maze: np.array):
        edge = self._dim #boarder
        moves = [(1, 0), (-1, 0), (0, -1), (0, 1)] #up, down, left, right
        random.shuffle(moves) #randomly choose direction to go first
        for x_dir, y_dir in moves:
            x_check, y_check = x_curr + (x_dir * 2), y_curr + (y_dir * 2) #check for double  wall
            if 0 < x_check < edge and 0 < y_check < edge and maze[x_check, y_check]: #check bounds
                x_clear, y_clear = x_curr + x_dir, y_curr + y_dir
                maze[x_check, y_check] = 0
                maze[x_clear, y_clear] = 0
                self._gen_solvable(x_check, y_check, maze)
                
                

    #Prints the maze with a boarder. Args: 2D array Ret: nothing
    def display(self, maze: np.array):
        #Define Locals
        dim = maze.shape[0]
        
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
    print(maze._bmaze)
    maze.display_random()
    maze.display_maze()