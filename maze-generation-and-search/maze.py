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
        self._row = lambda adj: adj // self._dim
        self._col = lambda adj: adj % self._dim
        self._graph = self.create_adj_matrix()
        self._maze = self.printable_matrix_maze()
        self._bmaze = self.add_boarder(self._maze)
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



    #Create printable maze from matrix 
    def printable_matrix_maze(self) -> np.array:
        dim = self._dim
        m_dim = (dim * 2) - 1 #to simmulate walls
        maze = np.ones((m_dim, m_dim), dtype=int) #start with full maze
        g_dim = dim * dim
        graph = self._graph
        row = self._row
        col = self._col
        
        #Open up each cell
        for i in range(0,m_dim,2):
            for j in range(0,m_dim,2): 
                maze[i,j] = 0
        
        #Mark open paths
        for vertex in range(0, dim * dim):
            right_marked = 0
            for adj in range(0, dim * dim): 
                row = self._row(adj)
                col = self._col(adj)
                if graph[vertex, adj] and not right_marked:
                    right_marked = 1
                    maze[row, col+1] = 0
                elif graph[vertex, adj] and right_marked:
                    maze[row+1, col] = 0
                    break
        for i in range(0, g_dim):
            if i+dim < g_dim:
                maze[graph[i, i+dim] = graph[i+dim, i] = random.randint(0,1)
            if (i + 1) % dim and i + 1 < g_dim:
                graph[i, i+1] = graph[i+1, i] = random.randint(0,1)
        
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
    def create_adj_matrix(self) -> list:
        dim = self._dim 
        g_dim = dim * dim
        graph = np.zeros((g_dim, g_dim), dtype=int)
        
        #50/50 chance of adjacent nodes connecting
        for i in range(0, g_dim):
            if i+dim < g_dim:
                graph[i, i+dim] = graph[i+dim, i] = random.randint(0,1)
            if (i + 1) % dim and i + 1 < g_dim:
                graph[i, i+1] = graph[i+1, i] = random.randint(0,1)

        return graph



    #Solves Maze via a depth first search
    #Arguments: none. Returns: Path of cells used to traverse or None
    def depth_search(self) -> list:   
        start = self._dim-1 #the top right corner of the maze
        path = [start] #numbering starts at 1 
        path = self._depth_search(start, path)
        return path

    def _depth_search(self, vertex: int, path: list) -> list:
        graph = self._graph
        g_dim = self._dim * self._dim

        #Walk adjacent vertices
        for adj in range(0, g_dim):
            if graph[vertex, adj] and adj not in path:
                path.append(adj)
                if adj == g_dim - self._dim: #end of maze
                    return path
                else:
                    return self._depth_search(adj, path)

        #No path found / dead end
        path.pop() 
        return None
            

#Testing things
if __name__ == "__main__":
    dim = int(input("Enter a Dimension for the maze: "))
    seed = int(input("Enter a Seed for the maze: "))
    maze = Maze(dim, seed)
    print(f"The seed: {maze._seed}")
    print(maze._graph)
    print(maze._maze)
    maze.display()
    print(maze.depth_search())

