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

#Sizes for arrays
sizes = [10, 100, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]

#Generate times for each size of plot (x is length, y is time)
for i in sizes:
   unsorted = random_array(i, i) #unsorted array

   #Get times 
   by = timeit.timeit(lambda: bubble_sort(unsorted), number=1)
   sy = timeit.timeit(lambda: selection_sort(unsorted), number=1)

   #Write to file
   b_file.write(f"{i},{by}\n")
   s_file.write(f"{i},{sy}\n")

#Close files
b_file.close()
s_file.close()