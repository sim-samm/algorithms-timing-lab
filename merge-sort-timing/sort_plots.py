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
# HW 4
# 10/31/24

'''
This file will be used to plot the sorting times for both the merge sort. 
Data will be read from the file merge_date. It will be plotted on a graph 
logarithmically.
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
            x_coords.append(math.log10(x))
            y_coords.append(math.log10(y))
    return x_coords, y_coords


#Read data from both files
bx_coords, by_coords = get_coords("merge_data.txt")


#Plot bubble and selection coordinates
plt.plot(bx_coords, by_coords, marker='o', linestyle='-', color='blue', label="Bubble Sort")


#Labels and title
plt.xlabel('Size')
plt.ylabel('Time')
plt.title("Merge Sort Logarithmic Plot of Time vs Size")

plt.show()

