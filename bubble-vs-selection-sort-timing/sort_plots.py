import matplotlib.pyplot as plt
# from scipy.stats import lineregress

# Simeon Sammons
# CS350
# HW 3
# 10/22/24

'''
This file will be used to plot the sorting times for both the bubble and
selection sorts. Data will be read from the files bubble_data and 
selection_data. It will be plotted on a graph logarithmically.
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
            x_coords.append(x)
            y_coords.append(y)
    return x_coords, y_coords


#Read data from both files
bx_coords, by_coords = get_coords("bubble_data.txt")
sx_coords, sy_coords = get_coords("selection_data.txt")


#Plot bubble and selection coordinates
plt.plot(bx_coords, by_coords, marker='o', linestyle='-', color='blue', label="Bubble Sort")
plt.plot(sx_coords, sy_coords, marker='*', linestyle='-', color='red', label="Selection Sort")

#Set log scale
plt.xscale('log')
plt.yscale('log')

#Labels and title
plt.xlabel('Size')
plt.ylabel('Time')
plt.title("Bubble vs. Selection Sort Algorithms")
plt.legend()

plt.show()

