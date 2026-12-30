import numpy as np
import random

'''
To run this program, ensure that numpy and random are installed as well as
the latest version of python.
'''

# Simeon Sammons
# CS350
# Homework Maze
# November 22, 2024

'''
This file will be used to generate an n x n maze using an adjacency matrix
and solve it using a depth first search. There is an option to display the 
maze as well. 

Running the program:
There will be an option to specify a dimension, number of runs, a seed, and
the option to display the maze. To test a single maze, choose one run. The
solvability percentage will be displayed upon completion of runs.
'''

class Maze:
    def __init__(self, dim: int, seed: int = None):
        self.set_seed(seed)
        self._dim = self.is_valid(dim)
        self._graph = self.create_adj_matrix(dim)
    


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
        if seed:
            random.seed(seed)



    #Create printable maze from matrix 
    def printable_matrix_maze(self) -> np.array:
        ROW = lambda adj: adj // self._dim #maps vertex to a row
        COL = lambda adj: adj % self._dim  #maps vertex to a column
        dim = self._dim
        m_dim = (dim * 2) - 1 #to simmulate walls
        maze = np.ones((m_dim, m_dim), dtype=int) #start with full maze
        graph = self._graph
        
        #Open up each cell
        for i in range(0,m_dim,2):
            for j in range(0,m_dim,2): 
                maze[i,j] = 0
        
        #Mark open paths
        for vertex in range(0, dim * dim):
            for adj in range(0, dim * dim): 
                if graph[vertex, adj] and adj == vertex + 1: #right
                    row = ROW(vertex) 
                    col = COL(vertex) 
                    row += row % dim #adjust for walls
                    col += col % dim
                    maze[row, col+1] = 0
                elif graph[vertex, adj] and adj == vertex + dim: #down
                    row = ROW(vertex) 
                    col = COL(vertex) 
                    row += row % dim #adjust for walls
                    col += col % dim
                    maze[row+1, col] = 0
                    break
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
        printable = self.printable_matrix_maze()
        bordered_maze = self.add_boarder(printable)
        maze = bordered_maze
        dim = maze.shape[0]

        #Maze Unicode Characters
        maze_chars = {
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
                    to_print = maze_chars.get(block)
                    #Print Block
                    if to_print is None:
                        print(" ", end='')
                    else: 
                        print(to_print, end='')
                else:
                    print(" ", end='')
            print() #newline



    #Solves the maze by performing a depth first search
    #Returns a list containing the path, otherwise returns None 
    def create_adj_matrix(self, dim: int) -> np.array:
        g_dim = dim * dim
        graph = np.zeros((g_dim, g_dim), dtype=int)
        
        #50/50 chance of adjacent nodes connecting
        for i in range(0, g_dim):
            if i+dim < g_dim: #down
                graph[i, i+dim] = graph[i+dim, i] = random.randint(0,1)
            if (i + 1) % dim and i + 1 < g_dim: #right
                graph[i, i+1] = graph[i+1, i] = random.randint(0,1)

        return graph



    #Solves Maze via a depth first search
    #Arguments: none. Returns: Path of cells used to traverse or None
    def depth_search(self) -> list:   
        start = self._dim-1 #top right corner of maze
        path = [start]      #path begins at start
        path = self._depth_search(start, path)
        if path is not None:
            path = [i + 1 for i in path] #start labels at 1 instead of 0
        return path

    #Arguments: a vertex and the current path
    #Returns: path to end if one exists otherwise None
    #Requires access to maze class data member adjacency matrix (graph)
    def _depth_search(self, vertex: int, path: list) -> list:
        graph = self._graph             #adjacency matrix
        g_dim = self._dim * self._dim   #graph dimensions (squared maze dim)
        end = g_dim - self._dim         #bottom left corner of maze

        #Walk adjacent vertices for edges
        for edge in range(0, g_dim):
            if graph[vertex, edge] and edge not in path:
                path.append(edge)
                if edge == end:
                    return path
                search = self._depth_search(edge, path)
                if search is not None:
                    return path

        #Path not found
        path.pop() 
        return None
            


#Testing things
if __name__ == "__main__":
    #Welcome Info
    print("\n---- Welcome to the Maze Simulator ----")
    print("\n\tSolutions are printed in linear format.")
    print("\t- Cells are numbered from 1 to Dimension x Dimension\n")
    print("--- Enter Information for Mazes ---\n")

    #Dimension and Runs Input
    dim = int(input("Maze Dimension (int): "))
    runs = int(input("Number of Runs (int): "))

    #Seed Input
    use_seed = ""
    while(use_seed != "n" and use_seed != "y"):
        use_seed = input("Use a random seed? (y/n): ")
    if use_seed == "y":
        seed = int(input("Random Seed (int): "))
    else:
        seed = None

    #Display Option
    disp_maze = ""
    while(disp_maze != "n" and disp_maze != "y"):
        disp_maze = input("Display the mazes? (y/n): ")
    if disp_maze == "y":
        disp = True
    else:
        disp = False

    #Run Mazes
    fails = 0
    for i in range(0, runs):
        maze = Maze(dim, seed)
        path = maze.depth_search() 
        if disp:
            maze.display()
            print(f"Path: {path}\n")
        if path is None:
            fails += 1

    #Display Success Rate
    success_rate = (runs - fails) / runs * 100
    print(f"\n----> Success Rate: {success_rate:.2f}%")


