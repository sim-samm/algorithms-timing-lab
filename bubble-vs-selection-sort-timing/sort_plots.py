# import matplotlib.pyplot as plt
import numpy as np
import timeit
from selection import selection_sort 
from bubble import bubble_sort 

# Simeon Sammons
# CS350
# HW 3
# 10/22/24

'''
This file will be used to plot the sorting times for both the bubble and
selection sorts. Random arrrays will be generated until the longest array
sort takes a few seconds to sort. These times iwll be plotted for time vs.
size of the array. 
'''


#Generates a random sized array from 0 - 20, with values 0 - 100.
#Arguments: a seed, and size. Returns: an array
def random_array(seed: int, size: int) -> np.array:
    np.random.seed(seed) #sets seed 
    return np.random.randint(0, 100, size) #create random elements

#Initialize coordinate lists
bubble_x = []
bubble_y = [] 
selection_x = []
selection_y = []

#Generate times for each size of plot (x is length, y is time)
for i in range(5):
   size = pow(10, i) #size of the array
   unsorted = random_array(i, size) #unsorted array

   #Update x coordinates
   bubble_x.append(size)
   selection_x.append(size)
   
   #Update y coordinates
   by = timeit.timeit(lambda: bubble_sort(unsorted), number=3)
   sy = timeit.timeit(lambda: selection_sort(unsorted), number=3)
   bubble_y.append(by)
   selection_y.append(sy)

#Print Results
print("Bubble Sizes and Times")
print(bubble_x, sep=', ')    
print(bubble_y, sep=', ')    
print("Selection Sizes and Times")
print(selection_x, sep=', ')    
print(selection_y, sep=', ')    


#convert to log of input size and output time, the slope will be linear
#do rise over run of for the logs of times and sizes, since it evaluates to 2
#the the equation has a quadratic result
