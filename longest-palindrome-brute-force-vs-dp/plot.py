
import math
import matplotlib.pyplot as plt

'''
To compile and run: 
1. Install the latest version of python
2. pip install math
3. pip install matplotlib
4. Run the program using command python test_sorts.py
'''

# Simeon Sammons
# CS350
# Dynamic Programming HW
# 12/02/24

'''
This file will be used to plot the search times for both the iterative 
and dynamic functions. Data will be read from the files iterative.txt 
and dynamic.txt. They will be plotted on the same graph for comparison.
'''

#Loads coordinates from files
#Arguments: file name #Returns x and y coordinates lists as a tuple
def get_coords(the_file: str) -> tuple:
    x_coords = []
    y_coords = []
    with open(the_file, 'r') as in_file:
        for line in in_file:
            x, y = line.strip().split(',')
            x = float(x)
            y = float(y)
            #Logarithmic graph
            x_coords.append(x)
            y_coords.append(y)
    return x_coords, y_coords


#Read data from both files
ix_coords, iy_coords = get_coords("iterative_worst.txt")
dx_coords, dy_coords = get_coords("dynamic_worst.txt")


#Plot Iterative 
plt.figure(1)
plt.plot(ix_coords, iy_coords, marker='o', linestyle='-', color='blue', label="Iterative")
plt.title("Iterative")
plt.xlabel('Length of String')
plt.ylabel('Time')
plt.savefig("iterative_plot_w.pdf")

#Plot Dynamic
plt.figure(2)
plt.plot(dx_coords, dy_coords, marker='*', linestyle='-', color='red', label="Dynamic")
plt.title("Dynamic")
plt.xlabel('Length of String')
plt.ylabel('Time')
plt.savefig("dynamic_plot_W.pdf")

plt.show()
