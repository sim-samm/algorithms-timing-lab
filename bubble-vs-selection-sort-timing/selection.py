import numpy as np

# Simeon Sammons
# CS350
# HW 3
# 10/22/24

# This file will be used to implement the selection sort algorithm. The 
# algorithm begins by scanning the array to find the smallest element, 
# then swaps it with the first. This repeats for the next element until
# the second to last element is reached.

#How to compile and run it:

def selection_sort(the_array: np.array) -> np.array:
    end = the_array.size # end of the array

    #Loop until second to last
    for i in range(0, end-1):

        #Set min as current index
        min = i 

        #Loop until the end, beginning in unsorted portion
        for j in range(i+1, end):

            #Find the next smallest
            if the_array[j] < the_array[min]: min = j

        #Swap the smallest with beginning of unsorted portion
        the_array[i], the_array[min] = the_array[min], the_array[i]

    return the_array

