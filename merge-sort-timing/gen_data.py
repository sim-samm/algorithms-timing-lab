import numpy as np
import timeit
from merge import merge_sort 

'''
To compile and run: 
1. Install the latest version of python
2. pip install numpy
3. pip install timeit
4. Run the program using command python test_sorts.py
'''

# Simeon Sammons
# CS350
# HW 4
# 10/31/24

'''
This file will be used to write the sorting times for both the bubble and
selection sorts. Random arrays will be generated until the longest array
sort takes a few seconds to sort. The data will be written to two separate
files.
'''


#Generates a random sized array 
#Arguments: a seed, and size. Returns: an array
def random_array(seed: int, size: int) -> np.array:
    np.random.seed(seed) #sets seed 
    return np.random.randint(0, 100, size) #create random elements


#Open write files
m_file =  open("merge_data.txt", "w")

#Sizes for arrays
# sizes = [10, 100, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]

#Generate times for each size of plot (x is length, y is time)
for i in range(1,7):
   unsorted = random_array(i, pow(10,i)) #unsorted array

   #Get times 
   my = timeit.timeit(lambda: merge_sort(unsorted), number=1)

   #Write to file
   m_file.write(f"{pow(10,i)},{my}\n")

#Close files
m_file.close()