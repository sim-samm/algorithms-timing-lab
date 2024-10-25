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
This file will be used to write the sorting times for both the bubble and
selection sorts. Random arrrays will be generated until the longest array
sort takes a few seconds to sort. The data will be written to two separate
files.
'''


#Generates a random sized array from 0 - 20, with values 0 - 100.
#Arguments: a seed, and size. Returns: an array
def random_array(seed: int, size: int) -> np.array:
    np.random.seed(seed) #sets seed 
    return np.random.randint(0, 100, size) #create random elements


#Open write files
b_file =  open("bubble_data.txt", "w")
s_file =  open("selection_data.txt", "w")

#Generate times for each size of plot (x is length, y is time)
for i in range(5):
   size = pow(10, i) #size of the array
   unsorted = random_array(i, size) #unsorted array

   #Get times 
   by = timeit.timeit(lambda: bubble_sort(unsorted), number=3)
   sy = timeit.timeit(lambda: selection_sort(unsorted), number=3)

   #Write to file
   b_file.write(f"{size},{by}\n")
   s_file.write(f"{size},{sy}\n")

#Close files
b_file.close()
s_file.close()

#convert to log of input size and output time, the slope will be linear
#do rise over run of for the logs of times and sizes, since it evaluates to 2
#the the equation has a quadratic result
