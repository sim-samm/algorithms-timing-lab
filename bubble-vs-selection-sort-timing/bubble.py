
import numpy as np

# Simeon Sammons
# CS350
# HW 3
# 10/22/24

# This file will be used to implement the bubble sort algorithm. The 
# algorithm compares the current element with the next element. They
# are swapped if they are out of order. This is repeated until the 
# array is sorted

def bubble_sort(the_array: np.array) -> np.array:
    end = the_array.size # end of the array

    #Loop until second to last
    for i in range(0, end-1):

        #loop until the beginning of the sorted portion
        for j in range(0, end-1-i):

            #bubble the larger elements to the end
            if the_array[j] > the_array[j+1]:

                #swap current element with the next
                the_array[j], the_array[j+1] = the_array[j+1], the_array[j] 
    
    return the_array