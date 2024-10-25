'''
To compile and run: 
1. Install the latest version of python
2. pip install numpy
3. Rename file with .py extension
4. Run the program using command python bubble_sort.py
'''

import numpy as np

# Simeon Sammons
# CS350
# HW 3
# 10/22/24

# This file will be used to implement the selection sort algorithm. The 
# algorithm begins by scanning the array to find the smallest element, 
# then swaps it with the first. This repeats for the next element until
# the second to last element is reached.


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


#Generates a random sized array from 0 - 20, with values 0 - 100.
#Arguments: a seed, and size. Returns: an array
def random_array(seed: int, size: int) -> np.array:
    np.random.seed(seed) #sets seed 
    return np.random.randint(0, 100, size) #create random elements


def main():
    #Get input from user
    good_input = False
    while not good_input:
        try:
            size = int(input("Enter a size for the array: "))
            seed = int(input("Enter a seed for random generator: "))
            good_input = True
        except ValueError:
            print("Please enter a whole number.")


    #Print results
    print("\nRandomly generated array:")
    unsorted = random_array(seed, size)
    print(*unsorted, sep=", ")

    print("\nThe sorted array:")
    sorted = selection_sort(unsorted)
    print(*sorted, sep=", ")

if __name__ == "__main__":
    main()