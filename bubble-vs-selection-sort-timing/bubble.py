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


def main():
    #Generates a random sized array from 0 - 20, with values 0 - 100.
    #Arguments: a seed, and size. Returns: an array
    def random_array(seed: int, size: int) -> np.array:
        np.random.seed(seed) #sets seed 
        return np.random.randint(0, 100, size) #create random elements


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
    sorted = bubble_sort(unsorted)
    print(*sorted, sep=", ")



if __name__ == "__main__":
    main()