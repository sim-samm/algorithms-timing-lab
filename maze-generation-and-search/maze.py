import numpy as np
import random
import copy as cp

'''
This file will be used to generate an n x n maze.
'''

class Maze:
    def __init__(self, dim: int, seed: int = 0):
        dim = self.is_valid(dim)
        self._seed = self.set_seed(seed)
        self._dim = dim
        self._mazedim = (dim * 2) - 1 #simulate walls
        self._maze = self.gen_rand(self._mazedim)
        self._bmaze = self.add_boarder(self._maze)
        self._graph = self.create_adj_list()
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
    


    #determines if dimension is an integer, forces floats to an integer
    #takes a dimension as an argument and returns an integer
    #prints error if dimension cannot be an integer
    def is_valid(self, num) -> int:
        try:
            num = int(num)
            return num
        except ValueError:
            print("maze expects integer values")
        return 0
    


    #Sets seed for maze. Returns an int
    def set_seed(self, seed: int) -> int:
        seed = self.is_valid(seed)
        seed = seed if seed else random.randint(0,9999)
        random.seed(seed)
        return seed 



    #Creates a randomized maze with n dimentions
    #Argument: dimension Returns: an n x n maze
    def gen_rand(self, dim: int) -> np.array:
        maze = np.zeros((dim, dim), dtype=int) 
        
        #Walls are 1, paths are 0, skip diaganols
        #Mark vertical walls
        for i in range(0,dim,2):
            for j in range(1,dim,2): 
                maze[i,j] = random.randint(0,1)

        #Mark horizontal walls, skipping vertical marks
        for i in range(1,dim,2):
            for j in range(0,dim,2):
                maze[i,j] = random.randint(0,1)

        #Remove diagonals
        for i in range(1,dim,2):
            for j in range(1,dim,2):
                up = 1 if i-1 >= 0 and maze[i-1,j] else 0
                down = 1 if i+1 < dim and maze[i+1,j] else 0
                left = 1 if j-1 >= 0 and maze[i, j-1] else 0
                right = 1 if j+1 < dim and maze[i, j+1] else 0
                adjacent = up + down + left + right
                if adjacent > 0:
                    maze[i,j] = 1
        
        #Setup beginning and end
        maze[0,-1] = maze[-1,0] = 0
        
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



    #Prints the maze with a boarder. Args: 2D array Ret: nothing
    def display(self):
        #Define Locals
        maze = self._bmaze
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
        print(f"The seed: {self._seed}")



    #Solves the maze by performing a depth first search
    #Returns a list containing the path, otherwise returns None 
    def create_adj_list(self) -> list:
        maze = self._maze
        dim = self._mazedim
        graph = []
        
        for i in range(0,dim,2):
            for j in range(0,dim,2): #check adjacent cells
                adj_list = []
                if i-1 >= 0 and not maze[i-1,j]: #up
                    adj_list.append((i-1, j))
                if i+1 < dim and not maze[i+1,j]: #down
                    adj_list.append((i+1, j))
                if j-1 >= 0 and not maze[i, j-1]: #left
                    adj_list.append((i, j-1))
                if j+1 < dim and not maze[i, j+1]: #right
                    adj_list.append((i, j+1))
                graph.append(cp.deepcopy(adj_list))

        #Convert to coords without walls
        for vertex in graph:
            for adj in vertex:
                adj = ((adj[0] // 2) + 1, (adj[1] // 2) + 1)

        return graph
            
        

    def _solve_maze(self, x: int, y: int, path: list) -> list:
        maze = self._maze #local
        new_x = x
        new_y = y

        #Check if at end
        if x == 0 and y == self._mazedim - 1:
            return path
        
        #Explore Maze
        moves = [(1, 0), (0, -1), (-1, 0), (0, 1)] #down, left, up, right
        for y_move, x_move in moves:
            if 0 <= y + y_move < self._mazedim and 0 <= x + x_move < self._mazedim:
                if not maze[y + y_move, x + x_move]: #open path (zero)
                    new_x += x_move * 2 
                    new_y += y_move * 2
                if 0 <= new_y < self._mazedim and 0 <= new_x < self._mazedim:
                    if (new_y, new_x) not in path:
                        path.append((new_y, new_x)) 
                        if self._solve_maze(new_x, new_y, path):
                            return path
                            
        
        #No path found / dead end
        path.pop() #remove dead end
        return None
            

#Testing things
if __name__ == "__main__":
    dim = int(input("Enter a Dimension for the maze: "))
    seed = int(input("Enter a Seed for the maze: "))
    maze = Maze(dim, seed)
    print(maze._maze)
    maze.display()
    print(maze._graph)
